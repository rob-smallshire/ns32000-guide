# LOGB*f*: Extract exponent

```{instruction} LOGBf
```

## Description

`LOGBf` finds the exponent of a number, without its bias, as a floating-point number {src}`ISM21 5-88`. It is the whole part of the logarithm to base 2 of the number's size.

It needs an NS32381 or later.

## Examples

```{example} LOGBF F3, F2
:values: |
:  F3 | H'418C0000 (17.5) | H'418C0000 (17.5)
:  F2 | H'C2250000 (-41.25) | H'40800000 (4.0)
17.5 lies between 16 and 32, so its exponent is 4.
```

## Timing

On an NS32381, National gives 36 clocks, once the FPU has its operands {src}`32381DS pdf 29`.

## Uses and pitfalls

- **Use it with {insn}`SCALBf`** to split a number into a power of two and a fraction from 1 to 2: the first step of a logarithm.
- **On an NS32081, take the bits from memory.** For a single at R1, `EXTSB 2(R1), R0, 7, 8` gets the exponent, with its bias of 127.

## See also

{insn}`SCALBf`, {insn}`EXTSi`, [Numbers](../floating-point/numbers.md)
