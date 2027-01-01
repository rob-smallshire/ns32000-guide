# TRUNC*fi*: Truncate floating to integer

```{instruction} TRUNCfi
```

## Description

`TRUNCfi` converts a floating-point number to an integer by dropping the fraction {src}`ISR 5-166`. It rounds towards zero, so 2.7 becomes 2 and −2.7 becomes −2.

The first letter after `TRUNC` is the precision of the source, and the second the length of the integer. If the integer doesn't fit, the FPU traps with an overflow.

## Examples

```{example} TRUNCFB F0, R0
:values: |
:  F0 | H'C0280000 (-2.625) | H'C0280000 (-2.625)
:  R0 | H'AAAAAAAA | H'AAAAAAFE (-2)
Only the low byte of R0 changes.
```

```{example} TRUNCLD F2, 8(SB)
Convert the double in F2 and F3.
```

## Timing

```{timings}
2 truncfd | TRUNCFD F1, R0 | To a register, depending on the number | 70
3 truncld | TRUNCLD F2, R0 | From double precision | 70
7 float-truncfd-rm | TRUNCFD F1, 8(R3) | To memory, even address | 77
3 mf-truncfd-a | TRUNCFD 4(R3), R0 | From memory, even address | 73
```

**With an NS32016 Rev. R and an NS32081 Rev. E** it takes about 3 clocks more {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

| To a register | Clocks |
|---|---|
| A positive number whose top bit is worth 2 to the power *k* | 59 + [shift(36 − *k*)](../floating-point/speed.md#shifting) |

{evidence}`modelled` Zero takes about 35 clocks to a byte and 37 to a double word {evidence}`measured`. For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## What we learnt by measuring

**On an NS32081 Rev. D, the FSR may say that an exact conversion was inexact.** For example, it does for 1, 3, 5, 7, 101 and −1, but not for 0, 2, 4 or 100. The integer is right.
National's list of errors describes it {src}`UI85 pdf 8`, and we have confirmed it {evidence}`measured`.

(inexact-not-reported)=
**It may also fail to say that a conversion was inexact.** In these cases the integer is right, but IF stays clear, TT is 0, and IEN causes no trap {evidence}`measured` {src}`PROBE`:

| Instruction | Not reported | Reported, as it should be |
|---|---|---|
| `TRUNCfi` | −0.75, giving 0, and −2.75, giving −2 | −1.75, giving −1 |
| {insn}`ROUNDfi`, {insn}`FLOORfi` | −1.75, giving −2 | −0.75, giving −1 |

The rounding mode makes no difference. Each number that went unreported is negative, ends in exactly .75, and gives an even integer {evidence}`inferred`. Positive numbers were all reported, and so were −0.25, −0.5, −0.875 and −0.999. This isn't on National's list.

So don't enable inexact traps when converting. To learn whether a number was whole, convert back and compare.

## Uses and pitfalls

- **This is what a C cast or Pascal's `TRUNC` needs.**
- **To get the fraction of a number,** truncate, convert back, and subtract:

```
        TRUNCFD F0, R0
        MOVDF   R0, F1
        SUBF    F1, F0          ; F0 = the fraction, with the number's sign
```
- **Check the size first** if the number may be too big. An overflow always traps on an NS32081.

## See also

{insn}`ROUNDfi`, {insn}`FLOORfi`, {insn}`MOVif`, [Exceptions](../floating-point/exceptions.md)
