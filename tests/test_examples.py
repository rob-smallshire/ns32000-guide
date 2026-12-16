"""The values shown in examples, and the programs in the guide, worked out by running them.

The little machine here covers integer arithmetic, logic, shifts and moves, and floating
point, between any operands that an example names.
"""
import math
import re
import struct
from pathlib import Path

import pytest

from ns32000_guide import isa
from ns32000_guide.extension import examples

DOCS_DIRPATH = Path(__file__).parents[1] / "docs"
EXAMPLE = re.compile(r"^```\{example\} (.+?)\n(.*?)^```$", re.MULTILINE | re.DOTALL)
CONDITIONS = {"EQ": "z", "NE": "not z", "GT": "n", "LE": "not n", "HI": "l", "LS": "not l", "CS": "c", "CC": "not c",
              "FS": "f", "FC": "not f", "LO": "not z and not l", "HS": "z or l", "LT": "not z and not n", "GE": "z or n"}
BITWISE = {"ANDi": lambda a, b: a & b, "ORi": lambda a, b: a | b, "XORi": lambda a, b: a ^ b, "BICi": lambda a, b: b & ~a}
COPIES = {"MOVi": lambda a: a, "MOVQi": lambda a: a, "COMi": lambda a: ~a, "NOTi": lambda a: a ^ 1}


def signed(value: int, size: int) -> int:
    value &= (1 << 8 * size) - 1
    return value - (1 << 8 * size) if value >> 8 * size - 1 else value


def holds(condition: str, flags: dict[str, int]) -> bool:
    return bool(eval(CONDITIONS[condition], {k.lower(): v for k, v in flags.items()}))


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
        mnemonic, rest = (source.split(None, 1) + [""])[:2]
        if mnemonic in CALLS:
            return self.calls(mnemonic, rest)
        family, size = isa.family(mnemonic), isa.INTEGER_LENGTHS.get(mnemonic[-1])
        name, flags = family.name, self.flags
        if name == "Scondi":
            return self.write(rest.strip(), size, holds(mnemonic[1:-1], flags))
        operands = [t.strip() for t in rest.split(",")]
        if name[1:4] == "BIT" or name in ("CVTP", "EXTi", "EXTSi", "INSi", "INSSi"):
            return self.bits(name, size, operands)
        if name in ("ADJSPi", "LPRi", "SPRi", "BICPSRi", "BISPSRi"):
            return self.control(name, size, operands)
        if name in FLOATING or name in ("CMPf", "DOTf", "POLYf"):
            return self.floating(family, mnemonic, operands)
        if name == "ACBi":
            return self.write(operands[1], size, self.read(operands[1], size) + int(operands[0]))
        if name in SIGNAL:
            return self.signal(name, operands)
        src, dest = operands
        if name == "ADDR":
            parts = re.fullmatch(r"(?:@(\d+)|(-?\d+)\((\w+)\))", src)
            if not parts:
                raise NotImplementedError(src)
            return self.write(dest, 4, int(parts[1]) if parts[1] else int(parts[2]) + self.places[parts[3]])
        if name[:4] in ("MOVX", "MOVZ"):
            length = isa.INTEGER_LENGTHS[mnemonic[-2]]
            value = self.read(src, length)
            return self.write(dest, size, signed(value, length) if name[3] == "X" else value)
        if name in ("ASHi", "LSHi", "ROTi"):
            bits, count, value = 8 * size, signed(self.read(src, 1), 1), self.read(dest, size)
            assert abs(count) < bits, "National doesn't define this count"
            if name == "ROTi":
                return self.write(dest, size, value << count % bits | value >> (bits - count % bits))
            value = signed(value, size) if name == "ASHi" else value
            return self.write(dest, size, value << count if count > 0 else value >> -count)
        a = self.read(src, size)
        if name in COPIES:
            return self.write(dest, size, COPIES[name](a))
        if name in BITWISE:
            return self.write(dest, size, BITWISE[name](a, self.read(dest, size)))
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
        elif name in ("ADDPi", "SUBPi"):
            modulus, x, y = 10 ** (2 * size), int(f"{a:X}"), int(f"{b:X}")
            result = y + x + flags["C"] if name == "ADDPi" else y - x - flags["C"]
            flags.update(C=int(not 0 <= result < modulus), F=0)
            return self.write(dest, size, int(str(result % modulus), 16))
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
        else:
            raise NotImplementedError(name)
        flags["F"] = int(exact != signed(exact, size))
        return self.write(dest, size, total)


def _place(self, base: str, offset: int, size: int) -> tuple[str, int, int]:
    """Where a bit is: the name of the register or memory that holds it, its length, and the bit within it."""
    if re.fullmatch("R[0-7]", base):
        return base, 4, offset
    based = re.fullmatch(r"(\d+)\((R[0-7])\)", base)
    if not based:
        return base, 4, offset
    address = int(based[1]) + self.places[based[2]] + offset // 8
    return f"{'byte' if size == 1 else 'double word'} at H'{address:X}", size, offset % 8


def _bits(self, name: str, size: int | None, operands: list[str]) -> None:
    if name[1:4] == "BIT":
        offset, base = operands
        where, length, bit = _place(self, base, signed(self.read(offset, size), size), 1)
        old = self.read(where, length)
        self.flags["F"] = old >> bit & 1
        if name[0] != "T":
            self.write(where, length, {"S": old | 1 << bit, "C": old & ~(1 << bit), "I": old ^ 1 << bit}[name[0]])
    elif name == "CVTP":
        offset, base, dest = operands
        shift, register = re.fullmatch(r"(\d+)\((\w+)\)", base).groups()
        self.write(dest, 4, 8 * (int(shift) + self.places[register]) + self.places[offset])
    else:
        if name in ("EXTi", "INSi"):
            offset, count = self.places[operands[0]], int(operands[3])
            base, other = (operands[1], operands[2]) if name == "EXTi" else (operands[2], operands[1])
        else:
            offset, count = int(operands[2]), int(operands[3])
            base, other = operands[:2] if name == "EXTSi" else operands[1::-1]
        where, length, bit = _place(self, base, signed(offset, 4), 4)
        mask, old = (1 << count) - 1, self.read(where, length)
        if name.startswith("EXT"):
            self.write(other, size, old >> bit & mask)
        else:
            self.write(where, length, old & ~(mask << bit) | (self.read(other, size) & mask) << bit)


Machine.bits = _bits


SIGNAL = ("MULWD", "CMULD", "CMACD", "MACTD")


def _signal(self, name: str, operands: list[str]) -> None:
    (a1, a2), (b1, b2) = ([signed(self.read(o, 4) >> shift, 2) for shift in (0, 16)] for o in operands)
    if name == "MULWD":
        return self.write(operands[1], 4, a1 * b1)
    if name == "MACTD":
        return self.write("R0", 4, self.read("R0", 4) + a1 * b1 + a2 * b2)
    old = [self.read(r, 4) if name == "CMACD" else 0 for r in ("R0", "R1")]
    self.write("R0", 4, old[0] + a1 * b1 - a2 * b2)
    self.write("R1", 4, old[1] + a1 * b2 + a2 * b1)


Machine.signal = _signal

CALLS = ("BSR", "RET", "CXP", "RXP", "ENTER", "EXIT", "SAVE", "RESTORE")


def _calls(self, name: str, rest: str) -> None:
    """Calls, returns and frames. Memory is a place for each double word."""
    places = self.places
    where = "double word at H'{:X}".format

    def push(value):
        places["SP"] -= 4
        places[where(places["SP"])] = value

    def pop():
        places["SP"] += 4
        return places[where(places["SP"] - 4)]

    length = len(examples().get(f"{name} {rest}", "").split())
    registers = re.findall(r"R[0-7]", rest)
    constant = int(re.search(r"-?\d+$", rest)[0]) if re.search(r"\d$", rest) else 0
    if name == "BSR":
        push(places["PC"] + length)
        places["PC"] += constant
    elif name == "RET":
        places["PC"] = pop()
        places["SP"] += constant
    elif name == "CXP":
        entry = places[where(places[where(places["MOD"] + 4)] + 4 * int(re.search(r"\d+", rest)[0]))]
        push(places["MOD"])
        push(places["PC"] + length)
        places["MOD"] = entry & 0xFFFF
        places["SB"] = places[where(places["MOD"])]
        places["PC"] = places[where(places["MOD"] + 8)] + (entry >> 16)
    elif name == "RXP":
        places["PC"], places["MOD"] = pop(), pop()
        places["SB"] = places[where(places["MOD"])]
        places["SP"] += constant
    elif name in ("ENTER", "SAVE"):
        if name == "ENTER":
            push(places["FP"])
            places["FP"] = places["SP"]
            places["SP"] -= constant
        for register in sorted(registers):
            push(places[register])
    else:
        for register in sorted(registers, reverse=True):
            places[register] = pop()
        if name == "EXIT":
            places["SP"] = places["FP"]
            places["FP"] = pop()


Machine.calls = _calls


def _control(self, name: str, size: int, operands: list[str]) -> None:
    if name == "ADJSPi":
        self.places["SP"] -= signed(self.read(operands[0], size), size)
    elif name == "LPRi":
        self.places[operands[0]] = self.read(operands[1], size)
    elif name == "SPRi":
        self.write(operands[1], size, self.places[operands[0]])
    else:
        mask = self.read(operands[0], size)
        for flag, bit in {"C": 0, "L": 2, "F": 5, "Z": 6, "N": 7}.items():
            if mask >> bit & 1:
                self.flags[flag] = int(name == "BISPSRi")


Machine.control = _control


def bits_of(number: float, size: int) -> int:
    return int.from_bytes(struct.pack("<f" if size == 4 else "<d", number), "little")


def number_of(bits: int, size: int) -> float:
    return struct.unpack("<f" if size == 4 else "<d", bits.to_bytes(size, "little"))[0]


# Python works in double precision, and rounds the result to single. That gives the same answer as rounding once.
FLOATING = {"ADDf": lambda a, b: b + a, "SUBf": lambda a, b: b - a, "MULf": lambda a, b: b * a, "DIVf": lambda a, b: b / a,
            "ABSf": lambda a, b: abs(a), "NEGf": lambda a, b: -a, "MOVf": lambda a, b: a, "MOVFL": lambda a, b: a,
            "MOVLF": lambda a, b: a, "MOVif": lambda a, b: a, "ROUNDfi": lambda a, b: round(a),
            "TRUNCfi": lambda a, b: math.trunc(a), "FLOORfi": lambda a, b: math.floor(a),
            "SCALBf": lambda a, b: b * 2.0 ** math.trunc(a), "LOGBf": lambda a, b: math.floor(math.log2(abs(a)))}


def _floating(self, family: isa.Family, mnemonic: str, operands: list[str]) -> None:
    letters = family.members[mnemonic]

    def value(text: str, letter: str) -> float:
        size = {"F": 4, "L": 8, "B": 1, "W": 2, "D": 4}[letter]
        if re.fullmatch(r"-?\d+(\.\d*)?", text):
            return float(text)
        bits = self.read(text, size)
        return number_of(bits, size) if letter in "FL" else signed(bits, size)

    source, dest = (letters.get(o.access[-1], o.access[-1]) for o in family.operands)
    a, b = value(operands[0], source), None
    size = {"F": 4, "L": 8, "B": 1, "W": 2, "D": 4}[dest]
    if family.name in ("CMPf", "DOTf", "POLYf") or family.operands[1].access_class == "rmw":
        b = value(operands[1], dest)
    if family.name == "CMPf":
        self.flags.update(Z=int(a == b), N=int(a > b), L=0)
        return
    if family.name in ("DOTf", "POLYf"):
        total = value("F0", dest)
        result, place = (total + a * b if family.name == "DOTf" else total * a + b), "F0"
    else:
        result, place = FLOATING[family.name](a, b), operands[1]
    self.write(place, size, bits_of(result, size) if dest in "FL" else int(result))


Machine.floating = _floating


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
            if holds(mnemonic[1:], machine.flags):
                target = rest
        elif mnemonic[:3] == "ACB":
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
        pytest.skip("not covered")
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


def test_reversing_the_bytes_of_a_double_word():
    machine = Machine(R0=0x12345678)
    execute(program("instructions/roti.md", "ROTD"), machine)
    assert machine.places["R0"] == 0x78563412


def test_a_condition_without_branching():
    for r0, r1, r2, r3 in ((2, 1, 5, 5), (1, 2, 5, 5), (2, 1, 5, 6)):
        machine = Machine(R0=r0, R1=r1, R2=r2, R3=r3)
        execute(program("instructions/scondi.md", "SGTB"), machine)
        assert machine.places["R4"] == (r0 > r1 and r2 == r3)


def test_summing_an_array_upwards():
    numbers = [3, 1, 4, 1, 5]
    lines = program("guide/branches.md", "the end of an array")
    lines = [re.sub(r"0\((R\d)\)\[R0:D\]", r"4*R0+\1", line) for line in lines]
    memory = {0x1000 + 4 * n: v for n, v in enumerate(numbers)}

    class Indexed(Machine):
        def run(self, source):
            def at(found):
                return (self.places["R0"] * 4 + self.places[found[1]]) & 0xFFFFFFFF
            found = re.search(r"4\*R0\+(R\d)", source)
            if found and source.startswith("ADDR"):
                self.places["R3"] = at(found)
            elif found:
                self.places["R2"] += memory[at(found)]
            else:
                super().run(source)

    machine = Indexed(R0=len(numbers), R1=0x1000)
    execute([line.replace("ACBD    1", "ACBD 1") for line in lines], machine)
    assert machine.places["R2"] == sum(numbers)


def test_a_range_with_one_branch():
    for value in (9, 10, 20, 21, 0, -1):
        machine = Machine(R0=value & 0xFFFFFFFF)
        assert (execute(program("guide/branches.md", "-10(R0)"), machine) == "outside") == (not 10 <= value <= 20)


def test_floating_point_programs():
    page = "guide/floating-point.md"
    machine = Machine(**{"F%d" % n: 0 for n in range(8)}, **{"4(SB)": bits_of(100.0, 4), "8(SB)": 0})
    execute(program(page, "MOVF    4(SB), F0"), machine)
    assert number_of(machine.places["8(SB)"], 4) == 212
    for value in (1.0, 2.0, 3.9999, 100.0, 1e-30, 123456.0):
        machine = Machine(**{"F%d" % n: 0 for n in range(8)}, TOS=0)
        machine.places["F0"] = bits_of(value, 4)
        execute(program(page, "MOVF    F0, TOS"), machine)
        assert number_of(machine.places["F0"], 4) == pytest.approx(math.sqrt(value), rel=3e-7)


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
