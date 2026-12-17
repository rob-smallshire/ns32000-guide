# NEG*f*: Negate floating

```{instruction} NEGf
```

## Description

`NEGf` copies a number and changes its sign, by inverting the sign bit {src}`ISR 5-116`. Zero becomes −0.

## Examples

```{example} NEGF F0, F2
:values: |
:  F0 | H'42250000 (41.25) | H'42250000 (41.25)
:  F2 | H'AAAAAAAA | H'C2250000 (-41.25)
```

## Timing

```{timings}
2 negf | NEGF F1, F0 | Registers
7 float-negl-rr | NEGL F4, F0 | Registers, double precision
7 float-negf-mr | NEGF 4(R3), F0 | Source in memory
7 float-negl-mr | NEGL 8(R3), F0 | The same, double precision
7 float-negf-rm | NEGF F1, 8(R3) | Destination in memory
7 float-negl-rm | NEGL F4, 16(R3) | The same, double precision
```

### Cost model

Between registers it takes 28 clocks {evidence}`modelled`. For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **For a number in memory, invert the bit yourself.** `IBITB 7, 3(R1)` changes the sign of the single at R1, for which `NEGF` would need the FPU twice.
- **It traps on a reserved operand,** though it only changes one bit.

## See also

{insn}`ABSf`, {insn}`SUBf`, {insn}`NEGi`, {insn}`IBITi`
