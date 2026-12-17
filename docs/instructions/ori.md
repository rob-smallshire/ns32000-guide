# OR*i*: Logical OR

```{instruction} ORi
```

## Description

`ORi` sets the bits of the destination that are 1 in the source, and leaves the others.

No flags change. To test the result, compare it with zero using `CMPQi`.

## Examples

```{example} ORB -6(FP), 11(SB)
:values: |
:  -6(FP) | H'D8 | H'D8
:  11(SB) | H'0B | H'DB
`11011000` OR `00001011` is `11011011`.
```

```{example} ORW R1, R0
:values: |
:  R1 | H'00001200 | H'00001200
:  R0 | H'AAAA0034 | H'AAAA1234
Join two halves that have been put in position.
```

## Timing

```{timings}
7 simple-ord-rr | ORD R1, R0 | Registers
7 simple-ord-mr | ORD 4(R3), R0 | From memory, even address
7 simple-ord-rm | ORD R1, 4(R3) | To memory, even address
7 simple-ord-mm | ORD 4(R3), 8(R3) | Memory to memory, both even
```

It takes exactly as long as {insn}`ADDi` in every form {evidence}`measured`, so use [the cost model for ADDi](addi.md#cost-model).

## Uses and pitfalls

- **To set a single bit** by its number, use `SBITi`, which also reports its old value.
- **To set a field of bits** to a value, use `INSi`. `ORi` can only turn bits on.
- **Combining Booleans:** if both operands are 0 or 1, so is the result.

## See also

{insn}`ANDi`, {insn}`XORi`, {insn}`BICi`, {insn}`SBITi`, {insn}`INSi`
