"""The instruction table, and taking instructions apart."""
import csv
from pathlib import Path

import pytest

from ns32000_guide import isa
from ns32000_guide.extension import examples

VECTORS_FILEPATH = Path(__file__).parents[2] / "ns32k-research/docs/spec/test-vectors.tsv"


def parts(source: str, text: str) -> list[tuple[str, str, str]]:
    return [(s.role, s.label, s.data.hex(" ").upper())
            for s in isa.split(isa.mnemonic_of(source), bytes.fromhex(text))]


def test_two_displacements_belong_to_their_operands():
    assert parts("ADDD 4(SB), -4(FP)", "03 D6 04 7C") == [
        ("basic", "basic instruction", "03 D6"), ("src", "displacement", "04"), ("dest", "displacement", "7C")]


def test_an_immediate_takes_the_operation_length():
    assert parts("MOVW H'1234, R0", "15 A0 12 34")[1] == ("src", "immediate", "12 34")


def test_bytes_left_over_are_an_error():
    with pytest.raises(ValueError, match="has 3 bytes"):
        isa.split("ADDB", bytes.fromhex("40 00 00"))


def test_mnemonics_find_their_family():
    assert isa.family("ADDD").name == "ADDi"
    assert isa.family("ADDF").name == "ADDf"
    assert isa.family("MOVDL").name == "MOVif"


def test_slugs_are_unique_to_a_family():
    names = {f.name for f in isa.families()}
    assert len({n.lower() for n in names}) == len(names)


def test_no_redirect_would_hide_a_family():
    slugs = {f.slug: f.name for f in isa.families()}
    for f in isa.families():
        for name in f.members:
            assert slugs.get(name.lower(), f.name) == f.name


@pytest.mark.parametrize("source", examples())
def test_every_example_splits(source):
    data = bytes.fromhex(examples()[source])
    assert b"".join(s.data for s in isa.split(isa.mnemonic_of(source), data)) == data


@pytest.mark.skipif(not VECTORS_FILEPATH.exists(), reason="needs ns32k-research beside this project")
def test_every_manual_example_splits():
    lines = [line for line in VECTORS_FILEPATH.read_text().splitlines() if not line.startswith("#")]
    tried, failed = 0, []
    for row in csv.DictReader(lines, delimiter="\t"):
        mnemonic = isa.mnemonic_of(row["source"])
        try:
            isa.family(mnemonic)
        except KeyError:
            continue
        if row["status"] == "vector":
            tried += 1
            try:
                isa.split(mnemonic, bytes.fromhex(row["hex"]))
            except (ValueError, IndexError, KeyError) as exc:
                failed.append(f"{row['source']}: {exc!r}")
    assert not failed
    assert tried > 100


def test_placeholders_are_the_lower_case_parts_of_a_name():
    assert isa.placeholders("DIVf") == [("DIV", False), ("f", True)]
    assert isa.placeholders("MOVXiD") == [("MOVX", False), ("i", True), ("D", False)]
    assert isa.placeholders("Scondi")[1] == ("condi", True)
    assert isa.placeholders("DIVF") == [("DIVF", False)]


def test_every_first_byte_has_one_format():
    for byte in range(256):
        formats = {family.format for _, family in isa.starting_with(byte)}
        assert formats <= {isa.format_of(byte)}, f"{byte:02X}"


def test_every_encoding_fits_its_format():
    for family in isa.families():
        bits, frame = isa.pattern(family.fields), isa.pattern(isa.layout(family.format))
        assert len(bits) == len(frame), family.name
        if family.format != "5":            # the graphics instructions and SETCFG bend its zeros
            assert all(a == b for a, b in zip(frame, bits) if a != "x" and b != "x"), family.name
