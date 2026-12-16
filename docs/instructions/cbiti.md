# CBIT*i*: Clear bit

```{instruction} CBITi
```

## Description

`CBITi` copies a bit to {flag}`F`, then clears it {src}`ISR 5-36`.

The place is given by the base and offset, as explained in [Bits and bit fields](../guide/bits.md#a-base-and-an-offset). In a register, the offset
must be from 0 to 31. In memory, it can be any signed number of the operation's length.

## Examples

```{example} CBITD 4, R0
:values: |
:  R0 | H'00000011 | H'00000001
:  F | any | 1
Bit 4 was set, and is now clear.
```

```{example} CBITW R0, 0(R1)
:values: |
:  R0 | H'AAAA004C | H'AAAA004C
:  R1 | H'00001000 | H'00001000
:  byte at H'1009 | H'10 | H'00
:  F | any | 1
Bit 76 from H'1000 is bit 4 of the ninth byte after it.
```

## Timing

```{timings}
3 cbitd | CBITD R1, R0 | Bit in a register
- | CBITB R1, 0(R3) | Bit in memory
```

### Cost model

It is the same as [for SBITi](sbiti.md#cost-model). We timed `CBITi` only in a register, where the two agree, and National gives
them the same figures everywhere {src}`ISR B-6, B-10`.

## Uses and pitfalls

- **F tells you whether the bit was set.**
- **With `FFSi`,** it makes [a loop over the 1 bits](ffsi.md#examples) of a number.
- **Use a longer operation length for larger offsets.** `CBITB` reaches from 128 bits below the base to 127 above, `CBITW` about 4 KB either way,
  and `CBITD` all of memory. The length affects only the offset; one byte of memory is read and written.
- **To clear several bits at once,** use `BICi` with a mask.

## See also

{insn}`SBITi`, {insn}`IBITi`, {insn}`TBITi`, {insn}`CBITIi`, {insn}`BICi`, {insn}`FFSi`
