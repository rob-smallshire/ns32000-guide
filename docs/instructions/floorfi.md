# FLOOR*fi*: Floor floating to integer

```{instruction} FLOORfi
```

## Description

`FLOORfi` converts a floating-point number to the largest integer that isn't above it {src}`ISR 5-71`. It rounds down, so 2.7 becomes 2 and −2.7 becomes −3.

The first letter after `FLOOR` is the precision of the source, and the second the length of the integer. If the integer doesn't fit, the FPU traps with an overflow.

## Examples

```{example} FLOORFB F0, R0
:values: |
:  F0 | H'C0280000 (-2.625) | H'C0280000 (-2.625)
:  R0 | H'AAAAAAAA | H'AAAAAAFD (-3)
Only the low byte of R0 changes.
```

```{example} FLOORLD F2, 16(SB)
Convert the double in F2 and F3.
```

## Timing

```{timings}
3 floorfd | FLOORFD F1, R0 | To a register, depending on the number | 70
3 floorld | FLOORLD F2, R0 | From double precision | 70
7 float-floorfd-mr | FLOORFD 4(R3), R0 | From memory, even address | 73
7 float-floorfd-rm | FLOORFD F1, 8(R3) | To memory, even address | 77
```

**With an NS32016 Rev. R and an NS32081 Rev. E** it takes 3 to 7 clocks more {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

| To a register | Clocks |
|---|---|
| A positive number whose top bit is worth 2 to the power *k* | 59 + [shift(36 − *k*)](../floating-point/speed.md#shifting) |
| A negative number | 12 more |
| A negative number with a fraction | 6 more again |

{evidence}`modelled` Zero takes about 35 clocks to a byte and 37 to a double word {evidence}`measured`. For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## What we learnt by measuring

**On an NS32081 Rev. D, the FSR may say that an exact conversion was inexact.** For example, it does for 1, 3, 5, 7, 101 and −1, but not for 0, 2, 4 or 100. The integer is right.
National's list of errors describes it {src}`UI85 pdf 8`, and we have confirmed it {evidence}`measured`.

**It may also fail to report an inexact conversion,** such as that of −1.75 {evidence}`measured`. See {insn}`TRUNCfi`, under [what we learnt](truncfi.md#inexact-not-reported).

So don't enable inexact traps when converting. To learn whether a number was whole, convert back and compare.

## Uses and pitfalls

- **It suits coordinates and steps of time,** where the result should fall the same way on both sides of zero. {insn}`TRUNCfi` makes a double-sized step at zero.
- **To round up,** negate the number, use `FLOORfi`, and negate the integer.
- **Check the size first** if the number may be too big. An overflow always traps on an NS32081.

## See also

{insn}`ROUNDfi`, {insn}`TRUNCfi`, {insn}`MOVif`, [Exceptions](../floating-point/exceptions.md)
