# EXT*i*: Extract field

```{instruction} EXTi
```

## Description

`EXTi` copies a field of bits into the low end of its destination, and fills the rest of the destination with zeros {src}`ISR 5-64`. If the
field is longer than the destination, the top bits are lost.

The field's lowest bit is given by [a base and an offset](../guide/bits.md#a-base-and-an-offset). The offset must be in a register, and all 32 bits of it
count. The length is from 1 to 32 bits. If the field is in memory and longer than 25, it [must fit in four bytes](../guide/bits.md#fields-longer-than-25-bits).

## Examples

```{example} EXTW R0, 0(R1), R2, 7
:values: |
:  R0 | H'0000004C | H'0000004C
:  R1 | H'00001000 | H'00001000
:  double word at H'1009 | H'0000EF10 | H'0000EF10
:  R2 | H'AAAAAAAA | H'AAAA0071
Offset 76 is bit 4 of the byte at H'1009. The seven bits from there, `1110001`, are H'71.
```

```{example} EXTD R1, R0, R0, 4
:values: |
:  R1 | H'0000000C | H'0000000C
:  R0 | H'89ABCDEF | H'0000000C
Take the fourth hexadecimal digit, counting from 0, out of a register.
```

## Timing

```{timings}
7 bits-extd-r | EXTD R1, R2, R0, 8 | From a register, offsets from 0 to 31
7 bits-extd-m | EXTD R1, 0(R3), R0, 8 | From memory, offsets from 0 to 15
```

The field's length makes no difference {evidence}`measured`. National doesn't say what chooses a figure within its range. It is the offset:
the further the field is from bit 0 of the register, or of its first byte in memory, the longer it takes.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Starting bit *k*, in the register or the byte | From a register | From memory |
|---|---|---|
| 0 | 21 | 23 |
| 1 or more | 23 + *k* | 25 + *k* |

From memory, count a double word read.

## Uses and pitfalls

- **The result is unsigned.** For a signed field of *n* bits, shift it up to the top of the register with `ASHD`, then back down.
- **When the offset is fixed and below 8,** `EXTSi` needs no register.
- **A byte or word at a byte boundary** is quicker with `MOVZiD`.
- **From a register, a shift and an `ANDi`** does the same, but takes longer and two constants.

## See also

{insn}`EXTSi`, {insn}`INSi`, {insn}`MOVZiD`, {insn}`TBITi`, {insn}`LSHi`
