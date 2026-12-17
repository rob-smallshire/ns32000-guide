# Support chips

## Memory management: NS32082 and NS32382

| | NS32082 | NS32382 |
|---|---|---|
| For | NS32016, NS32032, NS32332 | NS32332 only |
| Address | 24 bits | 32 bits |
| Page | 512 bytes | 4 KB |
| Translations remembered | 32 | 32 |
| Breakpoint registers | 2 | 1 |
| Source | {src}`DB86 pdf 481` | {src}`DB86 pdf 520` |

These are slaves with instructions of their own, such as {insn}`LMR`. They also sit on the address bus. [Memory management](../memory-management/index.md) covers them.

**A board must be designed for one.** The processor needs extra clocks and a different arrangement of address signals.

## Clock: NS32201 and NS32C201

The *Timing Control Unit* divides a crystal by two, and gives the processor its two-phase clock. It also makes the read and write signals, and adds {term}`wait states <wait state>`
when the memory asks {src}`DB86 pdf 536`.

So a 12 MHz crystal means a 6 MHz processor.

National also announced an **NS32301,** a 28-pin version for up to 15 MHz that supports the burst reads of the NS32332 {src}`DB86 4-49`.
We have found no evidence that it was ever sold. Its datasheet is marked "Advanced Information", which National used for
devices still to come {src}`DB86 1-11`.

The NS32332 needs an external TCU {src}`DB86 pdf 90`. The NS32532 has no need of one {src}`CPUNS32K`.

## Interrupts: NS32202

The *Interrupt Control Unit* has 16 inputs, and up to 16 more can be attached to it, for 256 in all. It also has two 16-bit counters {src}`32202DS pdf 1`.

**It is memory.** The processor acknowledges an interrupt by reading the vector from address `FFFE00`, so the ICU must be there {src}`ISR 2-24`. {insn}`RETI` tells it that the interrupt is over.
See [Interrupts](../architecture/traps.md).

Without an ICU, all interrupts use one vector. {insn}`SETCFG` chooses which way to work.

## DMA: NS32203

Moves blocks between memory and devices on four channels {src}`32203DS pdf 1`. It is programmed through memory, and has no instructions of its own.

## See also

[Memory management](../memory-management/index.md), [Traps and interrupts](../architecture/traps.md), [Revisions and errata](errata.md), [National's DB32016](../systems/db32016.md)
