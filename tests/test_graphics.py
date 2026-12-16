"""National's examples of the graphics instructions, as the pages show them, worked out from the pages' descriptions."""
import re
from pathlib import Path

INSTRUCTIONS_DIRPATH = Path(__file__).parents[1] / "docs" / "instructions"


def tables(name: str) -> list[list[bytes]]:
    """The rows of memory contents on a page, as bytes."""
    text = (INSTRUCTIONS_DIRPATH / f"{name.lower()}.md").read_text()
    rows = [re.findall(r"`((?:[0-9A-F]{2} ?){2,})`", line) for line in text.splitlines() if line.startswith("|")]
    return [[bytes.fromhex(cell) for cell in row] for row in rows if row]


def transfer(name, source, dest, shift, masks, width, invert=False):
    """One line of a block transfer."""
    dest, full = bytearray(dest) + bytearray(4), 0xFFFFFFFF
    source = source + bytes(2)
    for n in range(width):
        mask = masks[0] if n == 0 else masks[1] if n == width - 1 else 0 if name == "BBAND" else 0xFFFF
        word = int.from_bytes(source[2 * n:2 * n + 2], "little") ^ (0xFFFF if invert else 0)
        old = int.from_bytes(dest[2 * n:2 * n + 4], "little")
        if name == "BBAND":
            value = word | mask | 0xFFFF0000
            new = old & (value << shift | value >> 32 - shift) & full
        elif name == "BBOR":
            new = old | (word & mask) << shift
        else:
            new = old & ~(mask << shift) & full | (word & mask) << shift
        dest[2 * n:2 * n + 4] = new.to_bytes(4, "little")
    return bytes(dest[:-4])


def test_bbor():
    for source, before, after in tables("BBOR"):
        assert transfer("BBOR", source, before, 2, (0xF800, 0x00FF), 2) == after


def test_bband():
    for source, before, after in tables("BBAND"):
        assert transfer("BBAND", source, before, 2, (0x0003, 0xFFC0), 2, invert=True) == after


def test_bbstod():
    (s1, b1, a1), (s2, b2, a2), (b3, a3) = tables("BBSTOD")
    assert transfer("BBSTOD", s1 + s2, b1 + b2 + b3, 4, (0xFFFC, 0x3FFF), 4) == a1 + a2 + a3


def test_bitwt():
    (source, before, after), = tables("BITWT")
    assert transfer("BBOR", source, before, 2, (0xFFFF, 0xFFFF), 1) == after


def test_sbits():
    (before, after), = tables("SBITS")
    value = int.from_bytes(before, "little") | (1 << 12) - 1 << 8
    assert value.to_bytes(4, "little") == after


def test_tbits():
    (memory,), = tables("TBITS")
    bits, start = int.from_bytes(memory, "little"), 0x1F
    end = next(n for n in range(start, 64) if bits >> n & 1)
    assert (end, end - start) == (0x28, 9)
