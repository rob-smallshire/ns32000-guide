"""The values shown in examples, and the programs in the guide, worked out by running them.

The little machine here covers integer arithmetic, between any operands that an example names.
"""
import re
from pathlib import Path

import pytest

from ns32000_guide import isa

DOCS_DIRPATH = Path(__file__).parents[1] / "docs"
EXAMPLE = re.compile(r"^```\{example\} (.+?)\n(.*?)^```$", re.MULTILINE | re.DOTALL)
BRANCHES = {"EQ": "z", "NE": "not z", "GT": "n", "LE": "not n", "HI": "l", "LS": "not l"}


def signed(value: int, size: int) -> int:
    value &= (1 << 8 * size) - 1
    return value - (1 << 8 * size) if value >> 8 * size - 1 else value


class Machine:
    """Operands are kept by name, so 4(SB) is a place like R0. C, F, Z, N and L are flags."""

    def __init__(self, **places):
        self.places = {"R%d" % n: 0 for n in range(8)} | places
        self.flags = dict.fromkeys("CFZNL", 0)

    def read(self, name: str, size: int) -> int:
        number = re.fullmatch(r"(-?)(?:H'([0-9A-F]+)|(\d+))", name)
        if number:
            return (-1 if number[1] else 1) * (int(number[2], 16) if number[2] else int(number[3])) & (1 << 8 * size) - 1
        return self.places[name] & (1 << 8 * size) - 1

    def write(self, name: str, size: int, value: int) -> None:
        mask = (1 << 8 * size) - 1
        self.places[name] = self.places[name] & ~mask | value & mask

    def run(self, source: str) -> None:
        mnemonic, rest = source.split(None, 1)
        family, size = isa.family(mnemonic), isa.INTEGER_LENGTHS.get(mnemonic[-1])
        name, (src, dest) = family.name, [t.strip() for t in rest.split(",")]
        a, flags = self.read(src, size), self.flags
        if name in ("MOVi", "MOVQi"):
            return self.write(dest, size, a)
        if name in ("NEGi", "ABSi"):
            b, carry = 0, 0
            if name == "ABSi":
                value = abs(signed(a, size))
                flags["F"] = int(value != signed(value, size))
                return self.write(dest, size, value)
        else:
            b, carry = self.read(dest, size), flags["C"] if name in ("ADDCi", "SUBCi") else 0
        if name in ("ADDi", "ADDQi", "ADDCi"):
            exact, total = signed(a, size) + signed(b, size) + carry, a + b + carry
            flags["C"] = total >> 8 * size
        elif name in ("SUBi", "SUBCi", "NEGi"):
            exact, total = signed(b, size) - signed(a, size) - carry, b - a - carry
            flags["C"] = int(total < 0)
        elif name in ("CMPi", "CMPQi"):
            flags.update(Z=int(a == b), L=int(a > b), N=int(signed(a, size) > signed(b, size)))
            return None
        elif name == "MULi":
            return self.write(dest, size, a * b)
        elif name in ("MEIi", "DEIi"):
            high = "R%d" % (int(dest[1]) ^ 1)
            product = (self.read(high, size) << 8 * size | b)
            if name == "MEIi":
                product = a * b
            else:
                quotient, remainder = divmod(product, a)
                assert quotient < 1 << 8 * size, "the quotient doesn't fit"
                product = quotient << 8 * size | remainder
            self.write(dest, size, product)
            return self.write(high, size, product >> 8 * size)
        elif name in ("QUOi", "REMi", "DIVi", "MODi"):
            return self.write(dest, size, divide(name, signed(b, size), signed(a, size)))
        elif name == "ASHi":
            count = signed(a, 1)
            return self.write(dest, size, signed(b, size) << count if count > 0 else signed(b, size) >> -count)
        else:
            raise NotImplementedError(name)
        flags["F"] = int(exact != signed(exact, size))
        return self.write(dest, size, total)


def divide(name: str, dividend: int, divisor: int) -> int:
    down = dividend // divisor
    towards_zero = abs(dividend) // abs(divisor) * (1 if (dividend < 0) == (divisor < 0) else -1)
    return {"DIVi": down, "MODi": dividend - down * divisor,
            "QUOi": towards_zero, "REMi": dividend - towards_zero * divisor}[name]


def programs(page_filepath: Path) -> list[str]:
    """The plain code blocks on a page. The others say what they are after the opening fence."""
    blocks = re.findall(r"^```(.*)\n((?:.*\n)*?)^```$", page_filepath.read_text(), re.MULTILINE)
    return [body for kind, body in blocks if not kind]


def program(page: str, first: str) -> list[str]:
    """The lines of the program on a page that contains the given text, without comments."""
    block, = (b for b in programs(DOCS_DIRPATH / page) if first in b)
    return [line.split(";")[0].rstrip() for line in block.splitlines() if line.split(";")[0].strip()]


def execute(lines: list[str], machine: Machine) -> str:
    """Run a program until it ends or leaves for a label that isn't in it, which is returned."""
    labels = {line.split(":")[0]: n for n, line in enumerate(lines) if re.match(r"\w+:", line)}
    at = 0
    while at < len(lines):
        source = re.sub(r"^\w+:", "", lines[at]).strip()
        at += 1
        mnemonic, rest = source.split(None, 1)
        target = None
        if mnemonic == "BR":
            target = rest
        elif mnemonic[0] == "B":
            if eval(BRANCHES[mnemonic[1:]], {k.lower(): v for k, v in machine.flags.items()}):
                target = rest
        elif mnemonic == "ACBD":
            step, count, label = (t.strip() for t in rest.split(","))
            machine.write(count, 4, machine.read(count, 4) + int(step))
            target = label if machine.read(count, 4) else None
        else:
            pointed = re.sub(r"0\(R1\)", lambda _: f"@{machine.places['R1']}", source)
            machine.run(pointed)
        if target:
            if target not in labels:
                return target
            at = labels[target]
    return ""


def arithmetic_examples():
    for page in sorted(DOCS_DIRPATH.rglob("*.md")):
        for source, body in EXAMPLE.findall(page.read_text()):
            if ":values:" in body:
                yield pytest.param(source, body, id=f"{page.stem}: {source}")


@pytest.mark.parametrize("source, body", list(arithmetic_examples()))
def test_the_values_in_an_example(source, body):
    rows = [[c.strip() for c in line[1:].split("|")] for line in body.splitlines()
            if line.startswith(":") and line.count("|") == 2]
    number = {name: [re.match(r"H'([0-9A-F]+)", cell) for cell in cells] for name, *cells in rows}
    machine = Machine(**{name: int(cells[0][1], 16) for name, cells in number.items() if cells[0]})
    for name, before, _ in rows:
        if name in machine.flags and before != "any":
            machine.flags[name] = int(before)
    try:
        machine.run(source)
    except (NotImplementedError, TypeError):
        pytest.skip("not integer arithmetic")
    for name, _, after in rows:
        if name in machine.flags:
            assert machine.flags[name] == int(after), name
        else:
            assert machine.places[name] == int(number[name][1][1], 16), name


def test_the_table_of_signed_division():
    rows = re.findall(r"^\| (-?\d) ÷ (-?\d) \| (.+) \|$", (DOCS_DIRPATH / "guide/integer-division.md").read_text(), re.M)
    assert len(rows) == 5
    for dividend, divisor, results in rows:
        assert [int(r) for r in results.split("|")] == [
            divide(n, int(dividend), int(divisor)) for n in ("QUOi", "REMi", "DIVi", "MODi")]


M64 = (1 << 64) - 1
VALUES = (0, 1, 5, 0xFFFFFFFF, 0x1_0000_0000, 0x7FFF_FFFF_FFFF_FFFF, 0x8000_0000_0000_0000, M64, 0x1234_5678_9ABC_DEF0)
LONG = "guide/long-integers.md"


def pair(machine, low):
    return machine.places[f"R{low + 1}"] << 32 | machine.places[f"R{low}"]


@pytest.mark.parametrize("a", VALUES)
def test_64_bit_programs(a):
    halves = {"R0": a & 0xFFFFFFFF, "R1": a >> 32}
    for b in VALUES:
        machine = Machine(**halves, R2=b & 0xFFFFFFFF, R3=b >> 32)
        lines = program(LONG, "SUBCD   R1, R3")
        execute(lines[:2], machine)
        assert pair(machine, 2) == (a + b) & M64
        assert machine.flags["C"] == a + b >> 64
        execute(lines[2:], machine)
        assert pair(machine, 2) == b
        machine = Machine(**halves, R2=b & 0xFFFFFFFF, R3=b >> 32)
        assert execute(program(LONG, "greater"), machine) == ("greater" if signed(a, 8) > signed(b, 8) else "not_greater")
    machine = Machine(**halves)
    execute(program(LONG, "ADDQD   5, R0"), machine)
    assert pair(machine, 0) == (a + 5) & M64
    machine = Machine(**halves)
    execute(program(LONG, "NEGD"), machine)
    assert pair(machine, 0) == -a & M64


def test_long_multiplication_and_division():
    digits, factor = [0xFFFFFFFF, 0x89ABCDEF, 0xFFFFFFFF], 0xFFFFFFFB
    number = sum(d << 32 * n for n, d in enumerate(digits))
    machine = Machine(R0=3, R1=0, R4=factor, **{f"@{4 * n}": d for n, d in enumerate(digits)})
    execute(program(LONG, "MEID"), machine)
    product = sum(machine.places[f"@{4 * n}"] << 32 * n for n in range(3)) + (machine.places["R5"] << 96)
    assert product == number * factor
    machine = Machine(R0=3, R1=12, R4=10, **{f"@{4 * n}": d for n, d in enumerate(digits)})
    execute(program(LONG, "DEID"), machine)
    quotient = sum(machine.places[f"@{4 * n}"] << 32 * n for n in range(3))
    assert (quotient, machine.places["R3"]) == divmod(number, 10)


@pytest.mark.parametrize("value", [0, 1, 7, 8, 9, 100, -1, -7, -8, -9, -100])
def test_division_programs(value):
    page = "guide/integer-division.md"
    machine = Machine(R0=value & 0xFFFFFFFF)
    execute(program(page, "ASHD"), machine)
    assert signed(machine.places["R0"], 4) == divide("QUOi", value, 8)
    machine = Machine(R0=value & 0xFFFFFFFF, R1=3)
    execute(program(page, "QUOD"), machine)
    assert [signed(machine.places[r], 4) for r in ("R2", "R0")] == [divide(n, value, 3) for n in ("QUOi", "REMi")]


def test_every_program_assembles():
    pytest.importorskip("panasm")
    from ns32000_guide.refresh import assemble
    tried = 0
    for page in DOCS_DIRPATH.rglob("*.md"):
        for block in programs(page):
            labels = set(re.findall(r"^(\w+):", block, re.M))
            targets = set(re.findall(r"^(?:\w+:)?\s+(?:B[A-Z]{1,2}|ACB[BWD]) .*?(\w+)\s*(?:;.*)?$", block, re.M))
            assemble(block + "".join(f"{label}: NOP\n" for label in sorted(targets - labels)))
            tried += 1
    assert tried > 10
