"""The code on the DIVf page, against divisions timed on an NS32081 Rev. D."""
import re
from pathlib import Path

import pytest

PAGE_FILEPATH = Path(__file__).resolve().parents[1] / "docs/instructions/divf.md"

# Dividend, divisor, steps, and whether it took the extra 6 clocks.
MEASURED = [
    (1.5, 1.0, 26, False), (1.5, 1.5, 26, False), (1.5, 1.75, 26, False), (1.5, 1.875, 26, False),
    (1.5, 1.9375, 26, True), (1.5, 1.984375, 26, True), (1.0, 1.25, 26, True),
    (1.25, 1.5, 55, False), (1.0, 1.0, 55, True), (1.0, 1.5, 55, True), (1.0, 1.9375, 55, True),
]


@pytest.mark.parametrize("dividend, divisor, steps, extra", MEASURED)
def test_the_page_predicts_the_correction(dividend, divisor, steps, extra):
    namespace = {}
    exec(re.search(r"```python\n(.*?)```", PAGE_FILEPATH.read_text(encoding="utf-8"), re.S).group(1), namespace)
    assert namespace["corrected"](dividend, divisor, steps) is extra
