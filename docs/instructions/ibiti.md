# IBIT*i*: Invert bit

```{instruction} IBITi
```

## Description

`IBITi` copies a bit to {flag}`F`, then inverts it {src}`ISR 5-73`.

The place is given by the base and offset, as explained in [Bits and bit fields](../guide/bits.md#a-base-and-an-offset). In a register, the offset
must be from 0 to 31. In memory, it can be any signed number of the operation's length.

## Examples

```{example} IBITD 31, R0
:values: |
:  R0 | H'00000001 | H'80000001
:  F | any | 0
F holds the old value, not the new one.
```

```{example} IBITW R0, 1(R1)
:values: |
:  R0 | H'AAAA004C | H'AAAA004C
:  R1 | H'00001000 | H'00001000
:  byte at H'100A | H'EF | H'FF
:  F | any | 0
Invert bit 4 of the byte at H'100A.
```

## Timing

```{timings}
3 ibitd | IBITD R1, R0 | Bit in a register
7 bits-ibitb-m | IBITB R1, 0(R3) | Bit in memory
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
bit.invert | Bit in a register
bit.memory + bit.memory.invert | Bit in memory: count one byte read and written
```

Inverting a bit takes about 2 clocks more than setting it, in a register or in memory {evidence}`measured`.

## Uses and pitfalls

- **To switch something on and off in turn,** invert a bit and branch on F.
- **Use a longer operation length for larger offsets.** `IBITB` reaches from 128 bits below the base to 127 above, `IBITW` about 4 KB either way,
  and `IBITD` all of memory. The length affects only the offset; one byte of memory is read and written.
- **To invert several bits at once,** use `XORi` with a mask.
- **To reverse the sign of a floating-point number** in an integer register, invert its bit 31. `NEGf` does the same in an F register.

## See also

{insn}`SBITi`, {insn}`CBITi`, {insn}`TBITi`, {insn}`XORi`, {insn}`NOTi`
