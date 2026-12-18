# The family, year by year

Dates of chips vary between sources, partly because they were announced, sampled and sold at different times.

| Year | | Source |
|---|---|---|
| 1979 | National's first overview of the family, in November. It plans [three processors](origins.md#the-first-plan) | {src}`NS16K79` |
| 1980 | The instruction set is written down, in August | {src}`CPUNS32K` |
| 1982 | First chips on sale, as the NS16032, NS16081 and NS16082 | {src}`WIKIPEDIA` |
| 1983 | GENIX, National's own Unix. Its assembler sets the [syntax](../software/dialects.md) that this guide uses | {src}`GENIXAS` |
| 1984 | The name changes to Series 32000 on 8 May, and NS16032 to [NS32016](../chips/index.md#names). Texas Instruments agrees to make the chips too | {src}`DB84 pdf 9` {src}`CPUNS32K` |
| 1984 or 1985 | NS32032, with a 32-bit bus | {src}`WIKIPEDIA` |
| 1984 | Sequent's Balance 8000, with up to 12 processors | {src}`WIKIPEDIA` |
| 1985 | Texas Instruments publishes a manual for its TI32000 family. In April its processors and FPU are still marked "Product Preview" | {src}`TI85 pdf 282, 302, 322` |
| 1985 | NS32332. National describes [the faults of revision N](../chips/errata.md) of the NS32016 | {src}`WIKIPEDIA` {src}`UI85 pdf 2` |
| 1985 | Acorn's first ARM works, in April. Its Cambridge Workstation, with an NS32016, is announced in August | {src}`WILSON12 23` {src}`CPUNS32K` |
| 1987 | NS32532, with caches and MMU on the chip. The first embedded processor, the NS32CG16 | {src}`WIKIPEDIA` |
| 1988 | NS32580, for fast floating point | {src}`32580DS pdf 5` |
| 1991 | NS32GX320. [Swordfish](origins.md#swordfish) is announced, on 15 February | {src}`32GX320DS pdf 1` {src}`SWORDFISH91` |
| 1995 | National is still printing data sheets for the NS32CG16 and NS32C032 | {src}`32CG16DS pdf 1` {src}`32C032DS pdf 1` |

## How it grew

| | NS32016 | NS32532 |
|---|---|---|
| Clock | 6 to 10 MHz | 20 to 30 MHz |
| Data bus | 16 bits | 32 bits |
| Cache | none | 1.5 KB |

The NS32532 has more than 370,000 transistors {src}`32532DS pdf 1`. The NS32016 is said to have about 60,000 {src}`CPUNS32K`.

**Programs kept working.** A user's program for the first NS16032 runs on the last NS32532. Only operating systems had to change, for the new MMU and CFG.

## See also

[Processors](../chips/processors.md), [Other computers](../systems/other-computers.md)
