"""The hand-written table of operations, flags and traps, against both instruction set manuals.

Each manual gives every instruction a "Flags Affected" and a "Traps" paragraph. We compare which flags,
FSR fields and traps they name; the wording is ours, and is checked by eye. The manuals' transcripts
aren't part of this project, so these tests need ns32k-research beside it.
"""
import re
from pathlib import Path

import pytest

from ns32000_guide import isa
from ns32000_guide.extension import PSR_BITS, semantics, semantics_groups

TRANSCRIPTIONS_DIRPATH = Path(__file__).resolve().parents[2] / "ns32k-research/docs/transcriptions"
ISR = "ns32000-instruction-set-reference-manual-1984"
ISM21 = "series32000-instruction-set-manual-cpu-ns32k-net-2021"
needs_manuals = pytest.mark.skipif(not TRANSCRIPTIONS_DIRPATH.exists(), reason="needs ns32k-research")

TRAPS = {"UND", "ILL", "FPU", "DVZ", "OVF", "SVC", "BPT", "FLG", "ABT"}
# Garbled in the 1984 manual's transcript; checked by eye against the scanned pages 5-75, 5-141 and 5-31.
ISR_ILLEGIBLE = {"INDEXi", "Scondi", "BISPSRi"}


def paragraphs(slug: str) -> list[tuple[int, str]]:
    """Each instruction's printed page in chapter 5, and its flags and traps, in order."""
    lines = (TRANSCRIPTIONS_DIRPATH / slug / "transcript.txt").read_text(encoding="utf-8").splitlines()
    out, page, n = [], 0, 0
    while n < len(lines):
        if m := re.match(r"=== PDF page \d+(?: \(printed page (\S+)\))?", lines[n]):
            chapter, _, number = (m[1] or "").partition("-")
            page = int(number) if chapter == "5" and number.isdigit() else page if not m[1] else 0
        elif page > 2 and re.match(r"\s*Flags?[ .]Affected", lines[n]):
            start, text, in_traps = page, [], False
            for k, line in enumerate(lines[n:n + 75], n):
                if re.match(r"\s*(Examples?|NOTES?|Notes?)\b *:?", line):
                    break
                in_traps |= bool(re.match(r"\s*Traps? *:", line))
                following = next((later for later in lines[k:] if later.strip()), "")
                if in_traps and not line.strip() and not re.match(r"\s{12}", following):
                    break               # the next paragraph isn't indented, so the traps have ended
                if line.strip() and not line.startswith("==="):
                    text.append(line.strip())
            out.append((start, " ".join(text)))
        n += 1
    return out


def named(text: str) -> tuple[set[str], set[str], set[str]]:
    """The PSR flags, FSR fields and traps that a manual's paragraph says are affected."""
    flags_text, _, traps_text = re.sub(r"\s+", " ", text).replace("(IIL)", "(ILL)").replace("(UNL)", "(UND)").partition("Traps")
    psr_text = re.split(r"The FSR TT|FSR flags are", flags_text)[0]
    flags = set(re.findall(r"\b([CFZNL]) (?:is(?! not)|and L are)\b", psr_text.split("Because of")[0]))
    if "Z, N and L are affected" in psr_text:
        flags |= {"Z", "N", "L"}
    if re.search(r"src \"1\" bits|All flag states|All PSR flags", psr_text):
        flags = {"*"}
    fields = {f for f in ("UF", "IF", "TT") if re.search(rf"\b{f} (is|field)", flags_text)}
    if "All FSR flags" in flags_text:
        fields = {"*"}
    return flags, fields, {t for t in TRAPS if re.search(rf"\b{t}\b", traps_text)}


def in_manual_order(later: bool) -> list[list[str]]:
    """The families grouped as the manuals describe them, several sharing one paragraph."""
    pages: dict[tuple, list[str]] = {}
    for f in isa.families():
        if f.since == "32016" or (later and re.fullmatch(r"5-\d+", f.page)):
            names = pages.setdefault((f.since, f.page), [])
            if f.name not in names:
                names.append(f.name)
    return list(pages.values())


def ours(name: str) -> tuple[set[str], set[str], set[str]]:
    meaning = semantics()[name]
    return tuple(set(meaning.get(key, {})) for key in ("flags", "fsr", "traps"))


def test_every_family_is_described_once_and_grouped():
    assert set(semantics()) == {f.name for f in isa.families()}
    assert {m["group"] for m in semantics().values()} == set(semantics_groups())


def test_names_are_real():
    for name, meaning in semantics().items():
        assert set(meaning.get("flags", {})) <= set(PSR_BITS) - {""} | {"*"}, name
        assert set(meaning.get("fsr", {})) <= {"UF", "IF", "TT", "*"}, name
        assert set(meaning.get("traps", {})) <= TRAPS, name


@needs_manuals
def test_flags_and_traps_agree_with_the_1984_manual():
    found = paragraphs(ISR)
    checked, wrong = set(), []
    starts = sorted({int(f.page[2:]) for f in isa.families() if f.since == "32016"})
    for names in in_manual_order(later=False):
        start = int(next(f.page for f in isa.families() if f.name == names[0])[2:])
        end = next((s for s in starts if s > start), 1000)
        here = [text for page, text in found if start <= page < end]
        assert len(here) == (2 if names == ["LSHi"] else 1), names      # LXPD, since dropped, follows LSHi
        flags, fields, traps = named(here[0])
        for name in names:
            if name in ISR_ILLEGIBLE:
                continue
            checked.add(name)
            if ours(name)[:2] != (flags, fields) or ours(name)[2] - {"OVF"} != traps:
                wrong.append((name, ours(name), (flags, fields, traps)))
    assert not wrong
    assert len(checked) >= 100


@needs_manuals
def test_flags_and_traps_agree_with_the_2021_manual():
    """This one has the overflow trap and the later instructions. Its pages differ from the ISR's, so
    match its paragraphs by the instruction each names last before it."""
    text = (TRANSCRIPTIONS_DIRPATH / ISM21 / "transcript.txt").read_text(encoding="utf-8")
    names = {f.name for f in isa.families()}
    alias = {"BICPSRB": "BICPSRi", "BICPSRW": "BICPSRi", "BISPSRB": "BISPSRi", "BISPSRW": "BISPSRi",
             "MOVXBD": "MOVXiD", "MOVXWD": "MOVXiD", "MOVZBD": "MOVZiD", "MOVZWD": "MOVZiD"}
    owners, current = [], None
    in_chapter = False
    for line in text.splitlines():
        if m := re.match(r"=== PDF page \d+ \(printed page (\S+)\)", line):
            in_chapter = m[1].startswith("5-") and int(m[1][2:]) > 2 if m[1][2:].isdigit() else False
        if m := re.match(r"\s*Syntax[:.]\s+([A-Za-z]+)", line):
            current = alias.get(m[1], m[1])
        if in_chapter and re.match(r"\s*Flags? Affected", line):
            owners.append(current)
    found = [text for _, text in paragraphs(ISM21)]
    assert len(owners) == len(found)
    checked, wrong = set(), []
    for name, text in zip(owners, found):
        if name not in names:
            wrong.append(("unknown", name))
            continue
        checked.add(name)
        if ours(name) != named(text):
            wrong.append((name, ours(name), named(text)))
    assert not wrong
    assert len(checked) >= 95, names - checked
