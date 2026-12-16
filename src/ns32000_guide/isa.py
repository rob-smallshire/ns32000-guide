"""The instruction table, and how to take an encoded instruction apart."""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

DATA_DIRPATH = Path(__file__).resolve().parents[2] / "data"
INTEGER_LENGTHS = {"B": 1, "W": 2, "D": 4}
FLOAT_LENGTHS = {"F": 4, "L": 8}
CONDITIONS = {          # after a comparison of src1 with src2, and the flags tested: ISR 5-140
    "EQ": ("equal", "Z = 1"), "NE": ("not equal", "Z = 0"),
    "GT": ("greater, signed", "N = 1"), "LE": ("less or equal, signed", "N = 0"),
    "LT": ("less, signed", "Z = 0 and N = 0"), "GE": ("greater or equal, signed", "Z = 1 or N = 1"),
    "HI": ("higher, unsigned", "L = 1"), "LS": ("lower or the same, unsigned", "L = 0"),
    "LO": ("lower, unsigned", "Z = 0 and L = 0"), "HS": ("higher or the same, unsigned", "Z = 1 or L = 1"),
    "CS": ("carry set", "C = 1"), "CC": ("carry clear", "C = 0"),
    "FS": ("flag set", "F = 1"), "FC": ("flag clear", "F = 0")}


@dataclass(frozen=True)
class Field:
    """Part of the basic instruction: literal bits, or a named field."""
    name: str | None
    bits: str | None
    width: int


@dataclass(frozen=True)
class Operand:
    name: str
    kind: str
    access: str | None

    @property
    def access_class(self) -> str | None:
        return self.access.split(".")[0] if self.access else None


@dataclass(frozen=True)
class Family:
    name: str
    format: str
    suffixes: str
    fields: tuple[Field, ...]
    operands: tuple[Operand, ...]
    since: str
    page: str

    @property
    def slug(self) -> str:
        return self.name.lower()

    @property
    def width(self) -> int:
        return sum(f.width for f in self.fields)

    @property
    def operand_names(self) -> list[str]:
        return [o.name for o in self.operands]

    @property
    def members(self) -> dict[str, dict[str, str]]:
        """Each mnemonic of the family, with the suffix letters that make it."""
        if "cond" in self.suffixes:
            lengths = INTEGER_LENGTHS if "i=" in self.suffixes else [""]
            return {self.name.replace("cond", c).removesuffix("i") + n: {"cond": c, **({"i": n} if n else {})}
                    for c in CONDITIONS for n in lengths}
        out = {self.name: {}}
        for part in self.suffixes.split():
            if "=" in part:
                letter, values = part.split("=")
                out = {name.replace(letter, value, 1): {**chosen, letter: value}
                       for name, chosen in out.items() for value in values}
        return out


def _field(token: str) -> Field:
    if ":" in token:
        name, width = token.split(":")
        return Field(name, None, int(width))
    return Field(None, token, len(token))


def _fields(text: str) -> tuple[Field, ...]:
    """The fields of an encoding, with neighbouring literal bits joined."""
    out: list[Field] = []
    for field in map(_field, text.split()):
        if field.bits and out and out[-1].bits:
            bits = out.pop().bits + field.bits
            field = Field(None, bits, len(bits))
        out.append(field)
    return tuple(out)


def _operand(text: str) -> Operand:
    name, kind, *access = text.split(":")
    return Operand(name, kind, access[0] if access else None)


@cache
def families() -> tuple[Family, ...]:
    lines = (DATA_DIRPATH / "instructions.tsv").read_text(encoding="utf-8").splitlines()
    rows = csv.DictReader((line for line in lines if not line.startswith("#")), delimiter="\t")
    return tuple(Family(r["mnemonic"], r["format"], r["suffixes"], _fields(r["encoding"]),
                        tuple(_operand(o) for o in r["operands"].split(",") if o not in ("", "-")),
                        r["since"], r["isr"]) for r in rows)


def family(name: str) -> Family:
    """The family with this generic name or containing this mnemonic."""
    for f in families():
        if name == f.name or name in f.members:
            return f
    raise KeyError(name)


def placeholders(name: str) -> list[tuple[str, bool]]:
    """A family's name in pieces, each with whether it stands for a suffix: DIVf is DIV, then f.
    Mnemonics are all capitals, so the pieces in lower case are the placeholders."""
    return [(piece, piece.islower()) for piece in re.findall(r"[a-z]+|[^a-z]+", name)]


# --- formats --------------------------------------------------------------------------------

FORMATS = {         # 32C032DS 61-64. Within a format, `op` chooses the instruction.
    "0": "cond:4 1010", "1": "op:4 0010", "2": "gen:5 short:4 op:3 11 i:2", "3": "gen:5 op:4 11111 i:2",
    "4": "gen1:5 gen2:5 op:4 i:2", "5": "00000 short:4 0 op:4 i:2 00001110",
    "6": "gen1:5 gen2:5 op:4 i:2 01001110", "7": "gen1:5 gen2:5 op:4 i:2 11001110",
    "8": "gen1:5 gen2:5 reg:3 op:1 i:2 op:2 101110", "9": "gen1:5 gen2:5 op:3 f:1 i:2 00111110",
    "11": "gen1:5 gen2:5 op:4 0 f:1 10111110", "12": "gen1:5 gen2:5 op:4 0 f:1 11111110",
    "14": "gen:5 short:4 0 op:4 i:2 00011110", "18": "gen1:5 gen2:5 op:4 i:2 10001110"}
CONDITION_CODES = ("EQ", "NE", "CS", "CC", "HI", "LS", "GT", "LE", "FS", "FC", "LO", "HS", "LT", "GE")
SUFFIX_CODES = {"i": {"B": "00", "W": "01", "D": "11"}, "f": {"F": "1", "L": "0"},
                "cond": {name: f"{code:04b}" for code, name in enumerate(CONDITION_CODES)}}


def layout(number: str) -> tuple[Field, ...]:
    return _fields(FORMATS[number])


def pattern(fields: tuple[Field, ...], chosen: dict[str, str] | None = None) -> str:
    """The basic instruction's bits, most significant first, with x for each that can vary."""
    return "".join(f.bits or SUFFIX_CODES.get(f.name, {}).get((chosen or {}).get(f.name), "x" * f.width) for f in fields)


def matches(bits: str, value: str) -> bool:
    return all(a in ("x", b) for a, b in zip(bits, value, strict=True))


def operations(number: str) -> list[tuple[str, dict[str, str], Family]]:
    """The instructions of a format: each one's op bits, and any i, f, short or option bits that it fixes."""
    out = []
    for family in families():
        if family.format != number:
            continue
        bits, start, op, fixed = pattern(family.fields), 0, "", {}
        for field in layout(number):
            part = bits[start:start + field.width]
            start += field.width
            if field.name in ("op", "cond") and "x" not in part:
                op += part
            elif field.name in ("i", "f") and "x" not in part:
                fixed[field.name] = part
        out.append((op, fixed, family))
    return sorted(out, key=lambda row: row[0])


def starting_with(byte: int) -> list[tuple[str, Family]]:
    """The mnemonics whose encodings can begin with this byte."""
    return [(name, family) for family in families() for name, chosen in family.members.items()
            if matches(pattern(family.fields, chosen)[-8:], f"{byte:08b}")]


def format_of(byte: int) -> str:
    """The number of the format that a first byte belongs to. Every byte has one."""
    if byte & 3 == 2:
        low = byte & 15
        if low in (10, 2):
            return "0" if low == 10 else "1"
        if byte & 31 in (0b10110, 0b00110):
            return "15" if byte & 31 == 0b10110 else "19"
        if byte & 63 == 0b101110:
            return "8"
        return {0x0E: "5", 0x4E: "6", 0xCE: "7", 0x8E: "18", 0x1E: "14", 0x5E: "16", 0x9E: "13", 0xDE: "17",
                0x3E: "9", 0x7E: "10", 0xBE: "11", 0xFE: "12"}[byte]
    return "3" if byte >> 2 & 31 == 31 else "2" if byte >> 2 & 3 == 3 else "4"


# --- taking an instruction apart ------------------------------------------------------------

@dataclass(frozen=True)
class Segment:
    """A run of bytes with one job. `role` is an operand's name, or 'basic'."""
    label: str
    role: str
    data: bytes


def _displacement_length(first: int) -> int:
    return 1 if first < 0x80 else 2 if first < 0xC0 else 4


def _operand_length(operand: Operand, chosen: dict[str, str]) -> int:
    attribute = operand.access.split(".")[1]
    letter = chosen.get(attribute, attribute)
    return {**INTEGER_LENGTHS, **FLOAT_LENGTHS}[letter]


def split(mnemonic: str, data: bytes) -> list[Segment]:
    """The parts of one encoded instruction, in the order they are stored."""
    ins = family(mnemonic)
    chosen = ins.members[mnemonic]
    size = ins.width // 8
    word = int.from_bytes(data[:size], "little")
    values, position = {}, ins.width
    for field in ins.fields:
        position -= field.width
        if field.name:
            values[field.name] = word >> position & (1 << field.width) - 1
    out, at = [Segment("basic instruction", "basic", data[:size])], size

    def take(label: str, role: str, length: int) -> None:
        nonlocal at
        out.append(Segment(label, role, data[at:at + length]))
        at += length

    general = [(o, values[o.name]) for o in ins.operands if o.kind == "gen"]
    modes = []
    for operand, mode in general:
        if mode >= 0b11100:
            mode = data[at] >> 3
            take("index byte", operand.name, 1)
        modes.append((operand, mode))
    for operand, mode in modes:
        if mode == 0b10100:
            take("immediate", operand.name, _operand_length(operand, chosen))
        elif mode in (0b10000, 0b10001, 0b10010, 0b10110):
            take("displacement 1", operand.name, _displacement_length(data[at]))
            take("displacement 2", operand.name, _displacement_length(data[at]))
        elif 0b01000 <= mode <= 0b01111 or mode in (0b10101, 0b11000, 0b11001, 0b11010, 0b11011):
            take("displacement", operand.name, _displacement_length(data[at]))
    for operand in ins.operands:
        if operand.kind.startswith("disp"):
            take("displacement", operand.name, _displacement_length(data[at]))
        elif operand.kind.startswith("imm"):
            take("immediate", operand.name, 1)
    if at != len(data):
        raise ValueError(f"{mnemonic}: {data.hex(' ')} has {len(data)} bytes, but its fields take {at}")
    return out


MODE_NAMES = {0b10100: "immediate", 0b10101: "absolute", 0b10110: "external", 0b10111: "top of stack"}


def mode_name(mode: int) -> str:
    """The addressing mode that a five-bit field selects."""
    return ("register" if mode < 8 else "register relative" if mode < 16 else MODE_NAMES.get(mode)
            or ("memory relative" if mode < 0b10100 else "memory space" if mode < 0b11100 else "scaled index"))


def operand_modes(mnemonic: str, data: bytes) -> list[tuple[str, str, str | None]]:
    """Each general operand's name and addressing mode, and the base mode if it is scaled."""
    ins = family(mnemonic)
    word, position, at = int.from_bytes(data[:ins.width // 8], "little"), ins.width, ins.width // 8
    values, out = {}, []
    for field in ins.fields:
        position -= field.width
        if field.name:
            values[field.name] = word >> position & (1 << field.width) - 1
    for operand in ins.operands:
        if operand.kind == "gen":
            mode, base = values[operand.name], None
            if mode >= 0b11100:
                base = mode_name(data[at] >> 3)
                at += 1
            out.append((operand.name, mode_name(mode), base))
    return out


def mnemonic_of(source: str) -> str:
    return re.match(r"\s*([A-Za-z]+)", source).group(1).upper()
