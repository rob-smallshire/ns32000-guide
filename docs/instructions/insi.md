# INS*i*: Insert field

```{instruction} INSi
```

## Description

`INSi` copies the low bits of its source into a field, and leaves the bits around the field alone {src}`ISR 5-77`. If the source is shorter than
the field, the rest of the field is filled with zeros. If it is longer, its top bits are ignored.

The field's lowest bit is given by [a base and an offset](../guide/bits.md#a-base-and-an-offset). The offset must be in a register, and all 32 bits of it
count. The length is from 1 to 32 bits. If the field is in memory and longer than 25, it [must fit in four bytes](../guide/bits.md#fields-longer-than-25-bits).

## Examples

```{example} INSW R0, R2, 0(R1), 7
:values: |
:  R0 | H'0000004C | H'0000004C
:  R1 | H'00001000 | H'00001000
:  R2 | H'AAAAAA67 | H'AAAAAA67
:  double word at H'1009 | H'0000BBBB | H'0000BE7B
Put the low seven bits of R2 into the field that starts at bit 4 of the byte at H'1009.
```

```{example} INSD R1, 0, R0, 8
:values: |
:  R1 | H'00000008 | H'00000008
:  R0 | H'12345678 | H'12340078
Clear one byte of a register.
```

## Timing

```{timings}
7 bits-insd-r | INSD R1, R2, R0, 8 | Into a register, offsets from 0 to 31
7 bits-insd-m | INSD R1, R2, 0(R3), 8 | Into memory, offsets from 0 to 15
```

The field's length makes no difference {evidence}`measured`. The offset does: each bit of it costs 2 clocks.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Starting bit *k*, in the register or the byte | Into a register | Into memory |
|---|---|---|
| 0 | 32 | 34 |
| 1 or more | 38 + 2*k* | 40 + 2*k* |

Into memory, count a double word read and written.

## Uses and pitfalls

- **It always rewrites four bytes of memory.** See [the consequences](../guide/bits.md#fields-longer-than-25-bits).
- **When the offset is fixed and below 8,** `INSSi` needs no register.
- **To write a whole byte or word** at a byte boundary, use `MOVi`.
- **To set or clear the whole field,** insert -1 or 0.

## See also

{insn}`INSSi`, {insn}`EXTi`, {insn}`SBITi`, {insn}`CBITi`, {insn}`ORi`
