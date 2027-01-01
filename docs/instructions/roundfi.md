# ROUND*fi*: Round floating to integer

```{instruction} ROUNDfi
```

## Description

`ROUNDfi` converts a floating-point number to the nearest integer {src}`ISR 5-136`. A number exactly halfway goes to the even one, so 2.5 becomes 2 and 3.5 becomes 4.

The first letter after `ROUND` is the precision of the source, and the second the length of the integer. If the integer doesn't fit, the FPU traps with an overflow.

## Examples

```{example} ROUNDFB F0, R0
:values: |
:  F0 | H'40180000 (2.375) | H'40180000 (2.375)
:  R0 | H'AAAAAAAA | H'AAAAAA02 (2)
Only the low byte of R0 changes.
```

```{example} ROUNDLD F2, 12(SB)
Convert the double in F2 and F3.
```

## Timing

```{timings}
2 roundfd | ROUNDFD F1, R0 | To a register, depending on the number | 70
3 roundld | ROUNDLD F2, R0 | From double precision | 70
7 float-roundfd-mr | ROUNDFD 4(R3), R0 | From memory, even address | 73
7 float-roundfd-rm | ROUNDFD F1, 8(R3) | To memory, even address | 77
```

**With an NS32016 Rev. R and an NS32081 Rev. E** it takes about 3 clocks more {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

| To a register | Clocks |
|---|---|
| A positive number whose top bit is worth 2 to the power *k* | 59 + [shift(36 − *k*)](../floating-point/speed.md#shifting) |

{evidence}`modelled` Add 6 if a fraction is rounded up to the next integer, as with 1.5. Zero takes about 35 clocks to a byte and 37 to a double word {evidence}`measured`.

For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## What we learnt by measuring

**On an NS32081 Rev. D, the FSR may say that an exact conversion was inexact.** For example, it does for 1, 3, 5, 7, 101 and −1, but not for 0, 2, 4 or 100. The integer is right.
National's list of errors describes it {src}`UI85 pdf 8`, and we have confirmed it {evidence}`measured`.

**It may also fail to report an inexact conversion,** such as that of −1.75 {evidence}`measured`. See {insn}`TRUNCfi`, under [what we learnt](truncfi.md#inexact-not-reported).

So don't enable inexact traps when converting. To learn whether a number was whole, convert back and compare.

## Uses and pitfalls

- **It ignores the rounding mode in the FSR,** and always rounds to the nearest.
- **To round a half upwards,** as in school arithmetic, add 0.5 and use {insn}`FLOORfi`.
- **Check the size first** if the number may be too big. An overflow always traps on an NS32081.

## See also

{insn}`TRUNCfi`, {insn}`FLOORfi`, {insn}`MOVif`, [Exceptions](../floating-point/exceptions.md)
