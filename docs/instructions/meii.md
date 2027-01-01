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
7 multiply-meid-mr | MEID 0(R3), R4 | Source in memory, even address
7 multiply-meid-rm | MEID R1, 8(R3) | Destination in memory, even address
7 multiply-meid-mm | MEID 0(R3), 8(R3) | Both in memory
```

The operands' values make no difference {evidence}`measured`.

**On an NS32016 Rev. R** it takes 1 clock more, whatever the operands {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

In the [shared model](../timing/cost-model.md), the operation takes 16 clocks for each byte of length, and as well {evidence}`modelled`:

```{model-clocks}
MEIi.register | Both in registers
MEIi | Source in memory
MEIi.store | Destination in memory
MEIi.memory | Both
```

**The destination moves in halves.** Count one transfer to read its low half, and two to write both halves, each of the length in the mnemonic. So `MEIB` to memory takes as many bus cycles as `MEIW` at an even address.

## Uses and pitfalls

- **Did a product fit?** Multiply with `MEID`, then compare the high half with zero.
- **For signed numbers, correct the high half.** If one operand is negative, subtract the other from the high
  half. If both are, do both.
- **Name the even register.** On an NS32016 Rev. K, `MEIW R2, R1` uses R1 for the low half and R0 for the high half
  {evidence}`measured`. R3, R5 and R7 likewise pair with the even register below them, at every length. National doesn't define it.

## See also

{insn}`MULi`, {insn}`DEIi`, {insn}`ADDCi`, {insn}`MULWD`
