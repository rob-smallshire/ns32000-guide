# INSS*i*: Insert field, short

```{instruction} INSSi
```

## Description

`INSSi` does the same as `INSi`, but takes the offset and the length from the instruction instead of using a register
{src}`ISR 5-79`. It copies the low bits of its source into a field, and leaves the bits around the field alone.

**The offset must be from 0 to 7.** To reach further into memory, move the base along by whole bytes. The length is from 1 to 32 bits. If the field is in memory and longer than 25, it [must fit in four bytes](../guide/bits.md#fields-longer-than-25-bits).

## Examples

```{example} INSSW R2, 16(SB), 4, 7
:values: |
:  R2 | H'AAAAAA67 | H'AAAAAA67
:  16(SB) | H'0000BBBB | H'0000BE7B
Replace the seven bits from bit 4 of `16(SB)`.
```

```{example} INSSB 3, R0, 0, 2
:values: |
:  R0 | H'12345678 | H'1234567B
Set the low two bits of a register to 3.
```

## Timing

```{timings}
3 inssd-0-8 | INSSD R2, R0, 0, 8 | Into a register, offset 0
3 inssd-7-8 | INSSD R2, R0, 7, 8 | Into a register, offset 7
7 bits-inssd-m-0-8 | INSSD R2, 0(R3), 0, 8 | Into memory, offset 0
7 bits-inssd-m-7-8 | INSSD R2, 0(R3), 7, 8 | Into memory, offset 7
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Offset *k* | Into a register | Into memory |
|---|---|---|
| 0 | 46 | 39 |
| 1 or more | 52 + 2*k* | 45 + 2*k* |

Into memory, count a double word read and written. At offset 0 that gives 4 to 5 clocks too many.

It takes 14 clocks longer than {insn}`INSi` in a register, so in a loop it may be worth loading an offset register.

## Uses and pitfalls

- **It always rewrites four bytes of memory,** so don't use it on device registers. See [the consequences](../guide/bits.md#fields-longer-than-25-bits).
- **Bits above 7 of a register** are out of reach. Use `INSi`.

## See also

{insn}`INSi`, {insn}`EXTSi`, {insn}`MOVi`
