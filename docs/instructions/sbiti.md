# SBIT*i*: Set bit

```{instruction} SBITi
```

## Description

`SBITi` copies a bit to {flag}`F`, then sets it {src}`ISR 5-144`.

The place is given by the base and offset, as explained in [Bits and bit fields](../guide/bits.md#a-base-and-an-offset). In a register, the offset
must be from 0 to 31. In memory, it can be any signed number of the operation's length.

## Examples

```{example} SBITD 4, R0
:values: |
:  R0 | H'00000001 | H'00000011
:  F | any | 0
Bit 4 was clear, and is now set.
```

```{example} SBITW R0, 1(R1)
:values: |
:  R0 | H'AAAA004C | H'AAAA004C
:  R1 | H'00001000 | H'00001000
:  byte at H'100A | H'EF | H'FF
:  F | any | 0
The base is H'1001, and bit 76 is bit 4 of the ninth byte after it.
```

## Timing

```{timings}
3 sbitd | SBITD R1, R0 | Bit in a register
3 sbitb-m | SBITB R1, 0(R3) | Bit in memory
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
bit.set | Bit in a register
bit.memory + bit.memory.set | Bit in memory: count one byte read and written
```

## Uses and pitfalls

- **F tells you whether the bit was already set.** This makes a quick "have I been here before?" test.
- **To share a lock between processors,** use `SBITIi`.
- **Use a longer operation length for larger offsets.** `SBITB` reaches from 128 bits below the base to 127 above, `SBITW` about 4 KB either way,
  and `SBITD` all of memory. The length affects only the offset; one byte of memory is read and written.
- **To set several bits at once,** use `ORi` with a mask.

## See also

{insn}`CBITi`, {insn}`IBITi`, {insn}`TBITi`, {insn}`SBITIi`, {insn}`ORi`, {insn}`INSi`
