# SBITI*i*: Set bit, interlocked

```{instruction} SBITIi
```

## Description

`SBITIi` does just what `SBITi` does: it copies a bit to {flag}`F`, then sets it. While it does so, the processor holds its *Interlocked Operation*
pin active {src}`ISR 5-144`. The board can use this signal to keep other processors, and DMA, away from that memory until the instruction has
finished.

So nothing can change the bit between the moment it is read and the moment it is written. That makes it suitable for taking a
lock that several processors share.

## Examples

```{example} SBITIB 0, 0(R1)
:values: |
:  R1 | H'00001000 | H'00001000
:  byte at H'1000 | H'00 | H'01
:  F | any | 0
The lock was free, and is now ours. If F were 1, another processor would have it.
```

See [A lock](../guide/bits.md#a-lock) for the whole sequence.

## Timing

```{timings}
7 bits-sbitid-r | SBITID R1, R0 | Bit in a register
3 sbitib-m | SBITIB R1, 0(R3) | Bit in memory
```

It takes the same time as `SBITi`, on a board that has no use for the signal. See [its cost model](sbiti.md#cost-model).

## Uses and pitfalls

- **The board has to cooperate.** The processor only gives the signal. Whether it protects anything depends on the memory system.
- **With one processor, `SBITi` is enough.** Interrupts are taken between instructions, so they can't split either of them.
- **It isn't on every part.** The NS32AM16 family's data sheet leaves it out {src}`32AM16DS`.

## See also

{insn}`SBITi`, {insn}`CBITIi`, {insn}`TBITi`
