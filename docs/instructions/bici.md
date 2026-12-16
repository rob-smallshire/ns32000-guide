# BIC*i*: Bit clear

```{instruction} BICi
```

## Description

`BICi` clears the bits of the destination that are 1 in the source, and leaves the others. It is `ANDi` with the mask inverted.

No flags change. To test the result, compare it with zero using `CMPQi`.

## Examples

```{example} BICB R0, 3(SB)
:values: |
:  R0 | H'00000099 | H'00000099
:  3(SB) | H'F0 | H'60
Clearing the bits of `10011001` from `11110000` leaves `01100000`.
```

```{example} BICB H'20, R0
:values: |
:  R0 | H'AAAAAA61 | H'AAAAAA41
Clear bit 5, which turns an ASCII lower-case letter into a capital.
```

## Timing

National gives the same times as for `ADDi` {src}`ISR B-5, B-5`. We haven't timed it ourselves, so we assume they are
the same on the chip {evidence}`inferred`. See [the cost model for ADDi](addi.md#cost-model).

```{timings}
- | BICD R1, R0 | Registers
- | BICD 4(R3), R0 | From memory, even address
- | BICD R1, 4(R3) | To memory, even address
```

## Uses and pitfalls

- **The mask says what to remove.** With `ANDi` it says what to keep.
- **With `ORi`, it can set a field to a new value:** clear the field with `BICi`, then `ORi` the value in. `INSi` does both.
- **To clear a single bit** by its number, use `CBITi`, which also reports its old value.

## See also

{insn}`ANDi`, {insn}`ORi`, {insn}`CBITi`, {insn}`INSi`
