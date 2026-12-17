# MOVFL: Move floating to long

```{instruction} MOVFL
```

## Description

`MOVFL` converts a single-precision number to double precision {src}`ISR 5-99`. The result is always exact, as a double can hold any single.

## Examples

```{example} MOVFL 8(SB), F0
Convert a single from memory, into F0 and F1.
```

```{example} MOVFL F1, F2
:values: |
:  F1 | H'3F800000 (1.0) | H'3F800000 (1.0)
:  F2 | H'AAAAAAAAAAAAAAAA | H'3FF0000000000000 (1.0)
F2 here means the pair F2 and F3.
```

## Timing

```{timings}
2 movfl | MOVFL F1, F2 | Registers
7 float-movfl-mr | MOVFL 4(R3), F0 | Source in memory
7 float-movfl-rm | MOVFL F1, 8(R3) | Destination in memory
7 float-movfl-mm | MOVFL 4(R3), 8(R3) | Both in memory
```

### Cost model

Between registers it takes 30 clocks {evidence}`modelled`. For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **Converting doesn't add accuracy.** The extra digits are zeros in binary, so 0.1 as a single becomes 0.100000001490116… as a double.
- **Arithmetic on doubles costs little more** once they are in registers, so a long sum of singles may as well be kept as a double.
- **Don't let the destination pair overlap** a number that you still need. `MOVFL F0, F0` overwrites F1.

## See also

{insn}`MOVLF`, {insn}`MOVf`, {insn}`MOVif`
