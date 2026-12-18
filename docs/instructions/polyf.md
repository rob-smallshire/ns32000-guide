# POLY*f*: Polynomial step

```{instruction} POLYf
```

## Description

`POLYf` multiplies F0 by one number and adds another, leaving the result in F0, or in L0 for `POLYL` {src}`ISM21 5-124`. Repeating it works out a polynomial.

It needs an NS32381 or later.

## Examples

```{example} POLYF F2, F3
:values: |
:  F0 | H'C2250000 (-41.25) | H'C4323800 (-712.875)
:  F2 | H'418C0000 (17.5) | H'418C0000 (17.5)
:  F3 | H'41100000 (9.0) | H'41100000 (9.0)
```

To find 2*x*³ + 3*x*² + 5*x* + 7 with *x* in F2, start with the first coefficient and work along:

```
        MOVF    2.0, F0
        POLYF   F2, 3.0
        POLYF   F2, 5.0
        POLYF   F2, 7.0
```

## Timing

On an NS32381, National gives 61 clocks for `POLYF` and 68 for `POLYL`, once the FPU has its operands {src}`32381DS pdf 29`. We haven't timed it, as our hardware has an NS32081.

## Uses and pitfalls

- **On an NS32081, use a multiplication and an addition** for each step.
- **The variable comes first, and then the coefficient.**
- **Multiplying by zero can stop the machine,** on an NS32381 Rev. C. It and other revisions have [more faults](../chips/errata.md#ns32381) {src}`BUGS89 pdf 83`. Unless you know that your chip is free of them, use {insn}`MULf` and {insn}`ADDf`.

## See also

{insn}`DOTf`, {insn}`MULf`, {insn}`ADDf`, [Floating-point programs](../guide/floating-point.md)
