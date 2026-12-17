# SUB*f*: Subtract floating

```{instruction} SUBf
```

## Description

`SUBF` subtracts in single precision and `SUBL` in double. Each subtracts the source from the destination {src}`ISR 5-155`.

## Examples

```{example} SUBF F0, F7
:values: |
:  F0 | H'40840000 (4.125) | H'40840000 (4.125)
:  F7 | H'41F50000 (30.625) | H'41D40000 (26.5)
```

```{example} SUBL F2, 16(SB)
Subtract the double in F2 and F3 from one in memory.
```

## Timing

```{timings}
2 subf | SUBF F1, F0 | Registers, including zeros | 74
3 mf-subf-a | SUBF 4(R3), F0 | Source in memory, even address | 86
7 float-subf-rm | SUBF F1, 4(R3) | Destination in memory, even address
7 float-subl-rm | SUBL F4, 16(R3) | The same, double precision
```

### Cost model

The FPU changes the source's sign and adds. Use the table at {insn}`ADDf`, where "the signs agree" now means that they differ {evidence}`modelled`.

## Uses and pitfalls

- **Subtracting two numbers that are nearly equal loses accuracy.** The digits that agree cancel, and what is left came mostly from earlier rounding.
- **To change a number's sign, use {insn}`NEGf`.** Subtracting from zero takes longer, and gives +0 for zero.
- **To compare two numbers, use {insn}`CMPf`.** It can't overflow or underflow.

## See also

{insn}`ADDf`, {insn}`NEGf`, {insn}`CMPf`, [Floating point](../floating-point/index.md)
