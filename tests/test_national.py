"""National's estimates, worked out from its table, against figures worked out by hand."""
import pytest

from ns32000_guide.national import estimate


@pytest.mark.parametrize("source, low, high", [
    ("CMPW R0, TOS", 10, 10),               # National's own example, ISR B-4
    ("ADDD R1, R0", 4, 4),
    ("ADDD 4(R3), R0", 16, 16),
    ("ADDD R1, 5(R3)", 32, 32),
    ("MOVD 0(R3), 8(R3)", 25, 25),
    ("MOVD 0(R3)[R4:D], R0", 23, 23),
    ("MOVD EXT(0)+0, R0", 35, 35),
    ("MOVZBD 4(R3), R0", 15, 15),
    ("MULD R1, R0", 83, 83),
    ("DEID R1, R2", 97, 97),
    ("DIVD R1, R0", 126, 136),
    ("ASHD 3, R0", 20, 51),
    ("TBITD R1, R0", 6, 6),
    ("TBITB R1, 0(R3)", 24, 24),
    ("SBITB R1, 0(R3)", 28, 28),
    ("EXTD R1, R2, R0, 8", 21, 55),
    ("INDEXD R0, R1, R2", 93, 93),
    ("ADDF F1, F0", 74, 74),
    ("ADDF 4(R3), F0", 86, 86),
    ("ADDL 8(R3), F0", 97, 97),
    ("MOVF F1, 4(R3)", 38, 38),
    ("MOVL F4, 8(R3)", 49, 49),
    ("DIVF 4(R3), F0", 101, 101),
    ("DIVL 8(R3), F0", 142, 142),
    ("ADDF F1, 4(R3)", 97, 97),
])
def test_estimates(source, low, high):
    assert estimate(source) == (low, high)
