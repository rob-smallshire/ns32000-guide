# XOR*i*: Exclusive OR

```{instruction} XORi
```

## Description

`XORi` inverts the bits of the destination that are 1 in the source, and leaves the others.

No flags change. To test the result, compare it with zero using `CMPQi`.

## Examples

```{example} XORB -8(FP), -4(FP)
:values: |
:  -8(FP) | H'F0 | H'F0
:  -4(FP) | H'95 | H'65
The top four bits are inverted: `10010101` becomes `01100101`.
```

```{example} XORD R1, R0
:values: |
:  R1 | H'12345678 | H'12345678
:  R0 | H'12345679 | H'00000001
The result shows which bits differ.
```

## Timing

National gives the same times as for `ADDi` {src}`ISR B-5, B-10`. We haven't timed it ourselves, so we assume they are
the same on the chip {evidence}`inferred`. See [the cost model for ADDi](addi.md#cost-model).

```{timings}
- | XORD R1, R0 | Registers
- | XORD 4(R3), R0 | From memory, even address
- | XORD R1, 4(R3) | To memory, even address
```

## Uses and pitfalls

- **Applying the same mask twice** gives back the original.
- **To invert every bit,** use `COMi`, which needs no mask.
- **To invert a single bit** by its number, use `IBITi`, which also reports its old value.
- **To clear a register, `MOVQD 0, R0` is as short** as `XORD R0, R0`, and clearer.

## See also

{insn}`COMi`, {insn}`NOTi`, {insn}`ANDi`, {insn}`ORi`, {insn}`IBITi`
