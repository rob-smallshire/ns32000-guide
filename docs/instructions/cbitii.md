# CBITI*i*: Clear bit, interlocked

```{instruction} CBITIi
```

## Description

`CBITIi` does just what `CBITi` does: it copies a bit to {flag}`F`, then clears it. While it does so, the processor holds its *Interlocked Operation*
pin active {src}`ISR 5-36`. The board can use this signal to keep other processors, and DMA, away from that memory until the instruction has
finished.

So nothing can change the bit between the moment it is read and the moment it is written. That makes it suitable for releasing a
lock that several processors share.

## Examples

```{example} CBITIB 0, 0(R1)
:values: |
:  R1 | H'00001000 | H'00001000
:  byte at H'1000 | H'01 | H'00
:  F | any | 1
Release the lock.
```

See [A lock](../guide/bits.md#a-lock) for the whole sequence.

## Timing

```{timings}
7 bits-cbitid-r | CBITID R1, R0 | Bit in a register
7 bits-cbitib-m | CBITIB R1, 0(R3) | Bit in memory
```

It takes the same time as {insn}`CBITi`, on a board that has no use for the signal. See [the cost model](sbiti.md#cost-model).

## Uses and pitfalls

- **The board has to cooperate.** The processor only gives the signal. Whether it protects anything depends on the memory system.
- **With one processor, `CBITi` is enough.** Interrupts are taken between instructions, so they can't split either of them.
- **It isn't on every part.** The NS32AM16 family's data sheet leaves it out {src}`32AM16DS`.

## See also

{insn}`CBITi`, {insn}`SBITIi`, {insn}`TBITi`
