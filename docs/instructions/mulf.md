# MUL*f*: Multiply floating

```{instruction} MULf
```

## Description

`MULF` multiplies in single precision and `MULL` in double. The product replaces the destination {src}`ISR 5-113`.

## Examples

```{example} MULF F0, F7
:values: |
:  F0 | H'42250000 (41.25) | H'42250000 (41.25)
:  F7 | H'40A00000 (5.0) | H'434E4000 (206.25)
```

```{example} MULL -8(FP), 8(SB)
Multiply a static double by a local one.
```

## Timing

```{timings}
3 mulf | MULF F1, F0 | Registers, single precision | 48
3 ml-mull-r | MULL F4, F0 | Registers, double precision | 62
3 mf-mulf-a | MULF 4(R3), F0 | Source in memory, even address | 60
3 ml-mull-a | MULL 8(R3), F0 | The same, double precision | 85
7 float-mulf-rm | MULF F1, 4(R3) | Destination in memory, even address
7 float-mull-rm | MULL F4, 16(R3) | The same, double precision
```

### Cost model

| Between registers | Clocks |
|---|---|
| `MULF` | 53 |
| `MULL` | 67 |
| Either number is zero | 4 fewer in `MULF` |

{evidence}`modelled` For operands in memory, see [speed](../floating-point/speed.md#operands-in-memory).

## Uses and pitfalls

- **Multiply by a reciprocal instead of dividing,** when dividing many numbers by the same one.
- **To multiply two singles exactly, use `MULL`.** Convert both with {insn}`MOVFL` first. A double holds all 48 bits of the product.
- **To multiply by a power of two,** there is nothing quicker on an NS32081. Later FPUs have {insn}`SCALBf`.

## See also

{insn}`DIVf`, {insn}`ADDf`, {insn}`DOTf`, {insn}`POLYf`, [Floating point](../floating-point/index.md)
