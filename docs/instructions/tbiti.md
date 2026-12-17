# TBIT*i*: Test bit

```{instruction} TBITi
```

## Description

`TBITi` copies a bit to {flag}`F`, and changes nothing else {src}`ISR 5-164`. Branch on the result with `BFS` or `BFC`.

The place is given by the base and offset, as explained in [Bits and bit fields](../guide/bits.md#a-base-and-an-offset). In a register, the offset
must be from 0 to 31. In memory, it can be any signed number of the operation's length.

## Examples

```{example} TBITB 0, R0
:values: |
:  R0 | H'00000005 | H'00000005
:  F | any | 1
R0 is odd, so its bit 0 is set.
```

```{example} TBITW R0, 0(R1)
:values: |
:  R0 | H'AAAA004C | H'AAAA004C
:  R1 | H'00001000 | H'00001000
:  byte at H'1009 | H'10 | H'10
:  F | any | 1
The low word of R0 is 76, and 76 = 9 × 8 + 4. So this tests bit 4 of the ninth byte after H'1000.
```

## Timing

```{timings}
3 tbitd | TBITD R1, R0 | Bit in a register
3 tbitb-m | TBITB R1, 0(R3) | Bit in memory
```

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

```{model-clocks}
bit.test | Bit in a register
bit.memory + bit.memory.test | Bit in memory: count one byte read
```

## Uses and pitfalls

- **To test a number's sign,** compare it with zero using `CMPQi`, or test its top bit: `TBITB 31, R0`.
- **The result is in F, not Z.** Use `BFS` for "the bit is 1", and `BFC` for "the bit is 0".
- **Use a longer operation length for larger offsets.** `TBITB` reaches from 128 bits below the base to 127 above, `TBITW` about 4 KB either way,
  and `TBITD` all of memory. The length affects only the offset; one byte of memory is read.
- **To test several bits at once,** copy the number, use `ANDi` with a mask, and compare the result with zero.

## See also

{insn}`SBITi`, {insn}`CBITi`, {insn}`IBITi`, {insn}`FFSi`, {insn}`EXTi`, {insn}`Bcond`
