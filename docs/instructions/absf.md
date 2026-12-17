# ABS*f*: Absolute value floating

```{instruction} ABSf
```

## Description

`ABSf` copies a number and makes it positive, by clearing the sign bit {src}`ISR 5-8`.

## Examples

```{example} ABSF F0, F2
:values: |
:  F0 | H'C2250000 (-41.25) | H'C2250000 (-41.25)
:  F2 | H'AAAAAAAA | H'42250000 (41.25)
```

Test whether two numbers are within a small distance of each other:

```
        SUBF    F1, F0
        ABSF    F0, F0
        CMPF    F0, 0.001
        BLT     close_enough
```

## Timing

```{timings}
2 absf | ABSF F1, F0 | Registers
7 float-absl-rr | ABSL F4, F0 | Registers, double precision
7 float-absf-mr | ABSF 4(R3), F0 | Source in memory
7 float-absl-mr | ABSL 8(R3), F0 | The same, double precision
7 float-absf-rm | ABSF F1, 8(R3) | Destination in memory
7 float-absl-rm | ABSL F4, 16(R3) | The same, double precision
```

### Cost model

Between registers it takes 28 clocks {evidence}`modelled`. For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **It can't overflow,** unlike {insn}`ABSi`.
- **For a number in memory,** `CBITB 7, 3(R1)` clears the sign bit of the single at R1.

## See also

{insn}`NEGf`, {insn}`CMPf`, {insn}`ABSi`, {insn}`CBITi`
