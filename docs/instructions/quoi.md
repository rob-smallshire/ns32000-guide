# QUO*i*: Divide, rounding towards zero

```{instruction} QUOi
```

## Description

`QUOi` divides the destination by the source, and drops any fraction. Both are signed. Note the order: `QUOD R1, R0`
computes R0 ÷ R1.

It rounds towards zero, so -31 ÷ 16 gives -1. `DIVi` rounds down instead, and gives -2. They differ only when the quotient is
negative and not exact {src}`ISR 3-4`. [Dividing integers](../guide/integer-division.md) compares them.

**Division by zero traps,** and the destination keeps its old value {src}`ISR 3-6`.

## Examples

```{example} QUOB R0, R7
:values: |
:  R0 | H'AAAAAA05 | H'AAAAAA05
:  R7 | H'BBBBBB22 | H'BBBBBB06
34 ÷ 5 = 6, dropping the fraction. The rest of R7 is untouched.
```

```{example} QUOW 4(SB), 8(SB)
:values: |
:  4(SB) | H'0010 | H'0010
:  8(SB) | H'FFE1 | H'FFFF
-31 ÷ 16 = -1.
```

## Timing

```{timings}
3 quob | QUOB R1, R0 | Byte, registers
3 quow | QUOW R1, R0 | Word, registers
3 quod | QUOD R1, R0 | Double word, registers
3 mi-quod-a | QUOD 4(R3), R0 | Divisor in memory, even address
3 mi-quod-o | QUOD 5(R3), R0 | Divisor in memory, odd address
7 multiply-quod-rm | QUOD R1, 4(R3) | Dividend in memory, even address
```

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, plus an amount that depends on the signs
(dividend, then divisor) {evidence}`modelled`:

| +, + | -, + | +, - | -, - |
|---|---|---|---|
| 59 | 58 | 59 | 55 |

Add 1 if the divisor is in memory. If the dividend is in memory, take off 7 instead.

National's range is 4 to 6 clocks too low for this chip, at every length {evidence}`measured`.

## Uses and pitfalls

- **This is the division of C, Java and Fortran,** which round towards zero.
- **For the remainder,** use `REMi`. If you need both, multiply the quotient back and subtract, which is quicker than dividing twice.
- **For unsigned numbers,** use `DEIi`. `QUOD` would take 4,000,000,000 as negative.
- **One division overflows:** the most negative number by -1. Its quotient doesn't fit, and the NS32016 gives no sign.
  National doesn't say what the result is.

## See also

[Dividing integers](../guide/integer-division.md), {insn}`REMi`, {insn}`DIVi`, {insn}`MODi`, {insn}`DEIi`, {insn}`ASHi`, {insn}`DIVf`
