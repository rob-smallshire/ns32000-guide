# MEI*i*: Multiply extended

```{instruction} MEIi
```

## Description

`MEIi` multiplies two unsigned numbers and keeps the whole product, which is twice as long as either. Use it when a
product may not fit, and for [integers longer than 32 bits](../guide/long-integers.md).

The destination is twice the operation length. Before the instruction, its low half holds the number to
multiply. Afterwards it holds the whole product {src}`ISR 5-91`.

**In registers the destination is a pair,** named by its even register. `MEID R2, R0` multiplies R0 by R2, and puts the
low half of the product in R0 and the high half in R1. `MEIB` and `MEIW` use the low 8 or 16 bits of each register,
not one register for both halves.

**On the stack, allow for the product.** With {mode}`top of stack` as its destination, `MEIi` doesn't move the stack
pointer. Make room for the high half first, by pushing any value, and then push the number {src}`ISR 5-91`.

## Examples

```{example} MEIW R2, R0
:values: |
:  R2 | H'AAAA0020 | H'AAAA0020
:  R0 | H'BBBB1001 | H'BBBB0020
:  R1 | H'CCCCCCCC | H'CCCC0002
32 × 4097 = 131,104, or `H'00020020`. The low word goes in R0 and the high word in R1. The top halves of both are
untouched.
```

```{example} MEID R2, R0
:values: |
:  R2 | H'FFFFFFFF | H'FFFFFFFF
:  R0 | H'FFFFFFFF | H'00000001
:  R1 | H'00000000 | H'FFFFFFFE
The largest product of two double words.
```

## Timing

```{timings}
3 meib | MEIB R1, R2 | Byte, registers
3 meiw | MEIW R1, R2 | Word, registers
2 meid | MEID R1, R2 | Double word, registers
- | MEID 4(R3), R0 | From memory, even address
- | MEID R1, 4(R3) | To memory, even address
```

The operands' values make no difference {evidence}`measured`.

### Cost model

Use the [shared model](../timing/cost-model.md). Between registers, the operation takes 31 clocks plus 16 for each byte of
length: 47, 63 or 95 {evidence}`modelled`. We haven't timed it with operands in memory.

## Uses and pitfalls

- **Did a product fit?** Multiply with `MEID`, then compare the high half with zero.
- **For signed numbers, correct the high half.** If one operand is negative, subtract the other from the high
  half. If both are, do both.
- **Name the even register.** On an NS32016 Rev. K, `MEIW R2, R1` uses R1 for the low half and R0 for the high half
  {evidence}`measured`, but National doesn't define it.

## See also

{insn}`MULi`, {insn}`DEIi`, {insn}`ADDCi`, {insn}`MULWD`
