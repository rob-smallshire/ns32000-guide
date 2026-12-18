# EXTS*i*: Extract field, short

```{instruction} EXTSi
```

## Description

`EXTSi` does the same as `EXTi`, but takes the offset and the length from the instruction instead of using a register
{src}`ISR 5-66`. It copies a field of bits into the low end of its destination, and fills the rest with zeros.

**The offset must be from 0 to 7.** To reach further into memory, move the base along by whole bytes. The length is from 1 to 32 bits. If the field is in memory and longer than 25, it [must fit in four bytes](../guide/bits.md#fields-longer-than-25-bits).

**Note the order of the operands.** The base comes first, then the destination, the offset and the length.

## Examples

```{example} EXTSW 16(SB), R2, 4, 7
:values: |
:  16(SB) | H'EF10 | H'EF10
:  R2 | H'AAAAAAAA | H'AAAA0071
The seven bits from bit 4 of `16(SB)`. One byte holds both numbers: the offset in its top three bits, and the length less 1 in the rest.
```

```{example} EXTSD 2(R1), R0, 4, 3
Bits 20 to 22 of the double word at `0(R1)`.
```

## Timing

```{timings}
3 extsd-0-8 | EXTSD R2, R0, 0, 8 | From a register, offset 0
3 extsd-7-8 | EXTSD R2, R0, 7, 8 | From a register, offset 7
7 bits-extsd-m-0-8 | EXTSD 0(R3), R0, 0, 8 | From memory, offset 0
7 bits-extsd-m-7-8 | EXTSD 0(R3), R0, 7, 8 | From memory, offset 7
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Offset *k* | From a register | From memory |
|---|---|---|
| 0 | 32 | 32 |
| 1 or more | 34 + *k* | 34 + *k* |

From memory, count a double word read.

**The short form is the slower one.** It takes 11 clocks longer than `EXTi`, although it has less to fetch. If the offset is already in a
register, or a loop extracts the same field many times, `EXTi` is quicker.

## Uses and pitfalls

- **For the fields of a record,** whose places never change, this is the natural choice.
- **Don't put a [scaled index](../addressing-modes/scaled-index.md) on a register here.** With `R2[R3:B]` as the base, `EXTSi` may go wrong on most revisions of the chip. Write `0(R2)[R3:B]` {src}`BUGS89 pdf 13, 20`.
- **Bits above 7 of a register** are out of reach. Use `EXTi`.
- **The result is unsigned,** as with `EXTi`.

## See also

{insn}`EXTi`, {insn}`INSSi`, {insn}`ANDi`
