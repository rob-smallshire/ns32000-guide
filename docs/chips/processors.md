# Processors

All run the same instructions for ordinary programs. They differ in buses, speed, and how much of the system is on the chip.

| | NS32008 | NS32016 | NS32032 | NS32332 | NS32532 |
|---|---|---|---|---|---|
| Data bus | 8 bits | 16 | 32 | 32 | 32 |
| Address | 24 bits | 24 | 24 | 32 | 32 |
| Memory | 16 MB | 16 MB | 16 MB | 4 GB | 4 GB |
| Fastest clock, MHz | 10 | 10 | 10 | 15 | 30 |
| Instruction queue | 4 bytes | 8 | 8 | 20 | 8 |
| Caches | none | none | none | none | 512 bytes of code, 1024 of data |
| MMU | none | NS32082 | NS32082 | NS32382 or NS32082 | on the chip |
| Package | 48-pin DIP | 48-pin DIP | 68-pin | 84-pin PGA | 175-pin PGA |
| Source | {src}`DB86 pdf 412` | {src}`DB86 pdf 348` | {src}`DB86 pdf 219` | {src}`DB86 pdf 76` | {src}`32532DS pdf 1` |

The CMOS NS32C016 and NS32C032 reach 15 MHz {src}`DB86 pdf 284` {src}`32C032DS pdf 1`.

## NS32016

The processor that this guide measures. Each {term}`bus cycle` moves two bytes and takes four clocks. Fetching its own
instructions takes so much of that bus that short instructions are limited by it: see the [cost model](../timing/cost-model.md).

## NS32008

An NS32016 with half the bus. It can't have an MMU {src}`DB86 pdf 412`. We have no timings. Everything that the bus limits should take about
twice as long {evidence}`inferred`.

## NS32032

An NS32016 with twice the bus, and otherwise the same inside. National says that it typically uses less than half of its bus {src}`ARCH84 11`.
Its speed should therefore be nearer to National's published times, which leave fetching out {evidence}`inferred`.

National ran the same programs on both, at 10 MHz without wait states. The NS32016 took 8 to 32% longer {src}`AN464 1-2`. That is far from twice as long, because most of the time goes on other things than the bus.

National's 1986 databook also describes an **NS32132,** to be used in pairs that share a bus {src}`DB86 pdf 149`. Its datasheet is marked "Preliminary", which National used once
it had tested early silicon {src}`DB86 1-11`. The 1984 databook planned that and two more: an **NS32232,** with better microcode, and an **NS32C432** {src}`DB84 pdf 11`. We've found no sign of either since. The 1988 databook no longer describes the NS32132, and whether it was ever sold is doubtful {src}`CPUNS32K`. But an architect of the NS32532 remembers it as a very reliable chip that came too late {src}`ALPERT`.

## NS32332

The second generation: 32-bit addresses, burst reads, and bus cycles that can be tried again. National claimed two to three times
the speed of an NS32032 {src}`DB86 pdf 76`.

- **Displacements** use all 30 bits. See [Displacements](../encoding/displacements.md).
- **CFG has four more bits,** which choose a faster way of talking to slaves and the size of a page. {insn}`SETCFG` sets them. {src}`DB86 2-9`

## NS32532

The third generation, with more than 370,000 transistors {src}`32532DS pdf 1`. It has a four-stage pipeline, caches and an MMU on the chip.
National claimed more than ten times the throughput of an NS32032.

New for programmers:

- **{insn}`CINV`** empties the caches.
- **{insn}`LPRi` and {insn}`SPRi`** reach seven more registers, among them CFG, DCR and USP. See [Registers](../architecture/registers.md).
- **The V flag** turns on a trap for integer overflow. See the [PSR](../architecture/processor-status-register.md).
- **Breakpoints** have [registers of their own](../memory-management/debugging.md).
- **Pages are 4 KB,** not 512 bytes. See [Address translation](../memory-management/translation.md).

Neither its timing nor that of the NS32332 is covered by this guide. With a pipeline and caches, the time of one instruction depends on its neighbours.

## Telling them apart

No instruction reports the type. A program can try something that only the later chips have, and catch the {trap}`UND` trap. {insn}`CINV` is one, as format 14 has no such operation on an NS32016, and it trapped on our Rev. K {evidence}`measured`. It needs supervisor mode.

**Don't try reading CFG with {insn}`SPRi`.** Only the later chips have it, but on an NS32016 Rev. K it doesn't trap. It gives 8 {evidence}`measured`.

## See also

[Embedded processors](embedded-processors.md), [Revisions and errata](errata.md), [The family, year by year](../history/family.md)
