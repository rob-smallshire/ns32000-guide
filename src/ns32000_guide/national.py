"""National's estimate of an instruction's time, from the table and equations in ISR appendix B.

It covers instructions with one or two general operands. Pointers are taken to be even, so that an
operand is at an odd address when its last displacement is odd. There is no MMU.
"""
from __future__ import annotations

import csv
import re
from functools import cache

from ns32000_guide import isa

SIZES = {**isa.INTEGER_LENGTHS, **isa.FLOAT_LENGTHS}
INDEX_CLOCKS = {"B": 5, "W": 7, "D": 8, "Q": 10}


@cache
def table() -> dict[str, dict[str, dict[str, str]]]:
    lines = (isa.DATA_DIRPATH / "national.tsv").read_text(encoding="utf-8").splitlines()
    out: dict = {}
    for row in csv.DictReader((line for line in lines if not line.startswith("#")), delimiter="\t"):
        out.setdefault(row["family"], {})[row["form"]] = row
    return out


def _is_register(text: str) -> bool:
    return bool(re.fullmatch(r"[RF][0-7]", text))


def _is_immediate(text: str) -> bool:
    return bool(re.fullmatch(r"-?(H'[0-9A-F]+|\d+(\.\d+)?)", text))


def _transfer(text: str, size: int) -> int:
    """TOP: the clocks to read or write one operand."""
    if _is_register(text) or _is_immediate(text):
        return 0
    final = re.match(r"-?(\d+)\((?!\d)", text) or re.match(r"-?(\d+)\(", text)
    odd = bool(final) and int(final[1]) % 2 == 1
    cycles = 1 if size == 1 else size // 2 + odd
    return 4 * cycles - 1


def _address(text: str, access: str) -> int:
    """TEA: the clocks to find an operand."""
    index = re.fullmatch(r"(.+)\[R[0-7]:([BWDQ])\]", text)
    if index:
        base = index[1]
        return INDEX_CLOCKS[index[2]] + (5 if _is_register(base) else 4 if base == "TOS" else _address(base, access))
    if _is_register(text):
        return 2
    if text == "TOS":
        return {"write": 4, "read": 2}.get(access, 3)
    if text.startswith("EXT("):
        return 11 + 2 * 7
    if _is_immediate(text) or text.startswith("@"):
        return 4
    return 7 + 7 if text.count("(") == 2 else 5


# ISR B-12. For each form: addresses found, double words moved, and clocks. Where a pair is given, the
# first is for single precision and the second for double.
FLOATS = {
    "MOVf": {"MM": (2, (2, 4), 23), "RR": (0, 0, 27), "MR": (1, (1, 2), 23), "RM": (0, (1, 2), 27)},
    "ADDf": {"MM": (2, (3, 6), 70), "RR": (0, 0, 74), "MR": (1, (1, 2), 70), "RM": (1, (2, 4), 70)},
    "MULf": {"MM": (2, (3, 6), (44, 58)), "RR": (0, 0, (48, 62)), "MR": (1, (1, 2), (44, 58)), "RM": (1, (2, 4), (44, 58))},
    "DIVf": {"MM": (2, (3, 6), (85, 115)), "RR": (0, 0, (89, 119)), "MR": (1, (1, 2), (85, 115)), "RM": (1, (2, 4), (85, 115))},
    "ABSf": {"MM": (1, (2, 4), 20), "RR": (0, 0, 24), "MR": (1, (1, 2), 20), "RM": (0, (1, 2), 24)},
    "CMPf": {"MM": (2, (2, 4), 45), "RR": (0, 0, 49), "MR": (1, (1, 2), 45), "RM": (1, (1, 2), 45)},
    "MOVLF": {"MM": (1, 3, 23), "RR": (0, 0, 27), "MR": (1, 2, 23), "RM": (0, 1, 27)},
    "MOVFL": {"MM": (1, 3, 22), "RR": (0, 0, 26), "MR": (1, 1, 22), "RM": (0, 2, 26)}}
FLOATS |= {"SUBf": FLOATS["ADDf"], "NEGf": FLOATS["ABSf"]}


def _float(family: isa.Family, precision: str, texts: list[str]) -> int:
    """A floating-point instruction: each double word costs 4 clocks to pass to or from the FPU, and its
    transfer on the bus if it is in memory."""
    form = "".join("R" if _is_register(text) else "M" for text in texts)
    addresses, words, clocks = ((v[precision == "L"] if isinstance(v, tuple) else v) for v in FLOATS[family.name][form])
    in_memory = [(text, o) for text, o in zip(texts, family.operands, strict=True) if not _is_register(text)]
    chosen = in_memory if addresses == 2 else in_memory[:addresses]
    total = clocks + 4 * words + sum(_address(text, o.access_class) for text, o in chosen)
    size = {"F": 4, "L": 8}
    for text, o in in_memory:
        letter = precision if o.access.endswith(".f") else o.access[-1]
        doubles = size[letter] // 4             # a double-precision number is two double words
        total += _transfer(text, 4) * doubles * (2 if o.access_class == "rmw" else 1)
    return total


def estimate(source: str) -> tuple[int, int]:
    """The least and greatest clocks that National gives for one instruction."""
    mnemonic, _, rest = source.partition(" ")
    family = isa.family(mnemonic)
    if family.name in FLOATS:
        clocks = _float(family, family.members[mnemonic].get("f", ""), [t.strip() for t in re.split(r",(?![^\[]*\])", rest)])
        return clocks, clocks
    length = isa.INTEGER_LENGTHS.get(family.members[mnemonic].get("i", ""), 0)
    texts = [t.strip() for t in re.split(r",(?![^\[]*\])", rest)]
    general = [(text, o) for text, o in zip(texts, family.operands) if o.kind == "gen"]   # offset+length is two texts
    if family.name not in table():
        raise ValueError(f"National's table has no entry for {source}")
    for form, row in table()[family.name].items():
        kinds = ["R" if _is_register(text) else "M" for text, _ in general]
        if form == "any" or all(wanted in ("x", kind) for wanted, kind in zip(form, kinds, strict=True)):
            break
    else:
        raise ValueError(f"National's table has no form for {source}")

    general = general[:2]
    addressed = general[:int(row["tea"])]
    if len(addressed) == 1 and len(general) == 2 and _is_register(general[0][0]):
        addressed = general[1:]                      # the one that isn't a register
    clocks = sum(_address(text, o.access_class) for text, o in addressed)
    # The transfers of the operation's own length: one for the source, and the rest for the destination.
    count = int(row["topi"])
    sized = [text for text, o in general if o.access.endswith("i")]
    if count and length:
        shares = [count] if len(sized) == 1 else [1, count - 1]
        clocks += sum(_transfer(text, length) * share for text, share in zip(sized, shares, strict=True))
    for column, size in (("topb", 1), ("topw", 2), ("topd", 4)):
        for text, operand in general:
            if operand.access_class == "regaddr" or operand.access.endswith("." + {1: "B", 2: "W", 4: "D"}[size]):
                clocks += _transfer(text, size) * int(row[column])
    clocks += int(row["l"]) * length
    low, _, high = row["tcy"].partition("-")
    return clocks + int(low), clocks + int(high or low)
