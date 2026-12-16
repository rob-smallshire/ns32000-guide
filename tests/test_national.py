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
])
def test_estimates(source, low, high):
    assert estimate(source) == (low, high)
