# DIV*i*: Divide, rounding down

```{instruction} DIVi
```

## Description

`DIVi` divides the destination by the source, and rounds the quotient down to the next lower integer. Both are signed.
Note the order: `DIVD R1, R0` computes R0 ÷ R1.

Rounding down isn't the same as dropping the fraction: -97 ÷ 20 is -4.85, which `DIVi` makes -5 and `QUOi` makes -4
{src}`ISR 5-59`. [Dividing integers](../guide/integer-division.md) compares them.

**Division by zero traps,** and the destination keeps its old value {src}`ISR 3-6`, as do the flags {evidence}`measured`.

## Examples

```{example} DIVW 10(SP), 4(SP)
:values: |
:  10(SP) | H'000A | H'000A
:  4(SP) | H'006F | H'000B
111 ÷ 10 = 11.1, which rounds down to 11.
```

```{example} DIVD -6(FP), 12(SB)
:values: |
:  -6(FP) | H'00000014 | H'00000014
:  12(SB) | H'FFFFFF9F | H'FFFFFFFB
-97 ÷ 20 = -4.85, which rounds down to -5.
```

## Timing

```{timings}
3 divb | DIVB R1, R0 | Byte, registers
3 divw | DIVW R1, R0 | Word, registers
3 divd | DIVD R1, R0 | Double word, registers
7 multiply-divd-mr | DIVD 0(R3), R0 | Divisor in memory, even address
7 multiply-divd-rm | DIVD R1, 4(R3) | Dividend in memory, even address
```

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, plus an amount that depends on the signs
(dividend, then divisor) {evidence}`modelled`:

|  | +, + | -, + | +, - | -, - |
|---|---|---|---|---|
| Exact | 67 | 67 | 68 | 64 |
| Not exact | 63 | 69 | 70 | 60 |

Add 1 if the divisor is in memory. If the dividend is in memory, take off 7 instead.

## Uses and pitfalls

- **Dividing by a power of two?** `ASHi` by a negative count gives the same answer, because it rounds down as well. `ASHD -3, R0`
  divides by 8 in about 30 clocks.
- **For languages that round towards zero,** such as C, use `QUOi`.
- **For unsigned numbers,** use `DEIi`.
- **One division overflows:** the most negative number by -1. Its quotient doesn't fit, and the NS32016 gives no sign.
  National doesn't say what the result is. A Rev. K leaves the dividend as it was {evidence}`measured`.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`MODi`, {insn}`QUOi`, {insn}`REMi`, {insn}`DEIi`, {insn}`ASHi`, {insn}`DIVf`
