# MOD*i*: Modulus, rounding down

```{instruction} MODi
```

## Description

`MODi` divides the destination by the source as `DIVi` does, rounding down, and leaves the remainder in the
destination. Both are signed.

The result has the sign of the **divisor**, the source, or is zero {src}`ISR 5-93`. So with a positive divisor *n* it is always
from 0 to *n* - 1, which makes it the one for clocks, angles and circular buffers. `REMi` gives one with the sign of the
dividend. [Dividing integers](../guide/integer-division.md) compares them.

**Division by zero traps,** and the destination keeps its old value {src}`ISR 3-6`.

## Examples

```{example} MODB R0, R7
:values: |
:  R0 | H'00000010 | H'00000010
:  R7 | H'BBBBBBE1 | H'BBBBBB01
-31 ÷ 16 rounds down to -2, and -31 - (-2 × 16) = 1.
```

```{example} MODD R1, R0
:values: |
:  R1 | H'00000008 | H'00000008
:  R0 | H'FFFFFFFF | H'00000007
Stepping back from the start of a circular buffer of eight entries lands on the last one.
```

## Timing

```{timings}
3 modb | MODB R1, R0 | Byte, registers
3 modw | MODW R1, R0 | Word, registers
3 modd | MODD R1, R0 | Double word, registers
7 multiply-modd-mr | MODD 0(R3), R0 | Divisor in memory, even address
7 multiply-modd-rm | MODD R1, 4(R3) | Dividend in memory, even address
```

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, plus an amount that depends on the signs
(dividend, then divisor) {evidence}`modelled`:

|  | +, + | -, + | +, - | -, - |
|---|---|---|---|---|
| Exact | 59 | 58 | 59 | 56 |
| Not exact | 72 | 73 | 73 | 70 |

Add 1 if the divisor is in memory. If the dividend is in memory, take off 7 instead.

## Uses and pitfalls

- **Modulo a power of two?** `ANDi` gives the same answer far more quickly: `ANDD 7, R0` is R0 modulo 8, even for a
  negative R0.
- **This is the `%` of Python,** not that of C, which is `REMi`.
- **For unsigned numbers,** use `DEIi`.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`DIVi`, {insn}`REMi`, {insn}`QUOi`, {insn}`DEIi`, {insn}`ANDi`
