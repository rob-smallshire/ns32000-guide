# Chips

An NS32000 system is a set of chips. The processor can work alone, but shares its instruction set with
optional *slave processors*: one for floating point, and one for memory management.

| Page | Subject |
|---|---|
| [Processors](processors.md) | NS32008 to NS32532 |
| [Floating-point units](../floating-point/fpus.md) | NS32081, NS32181, NS32381 and NS32580 |
| [Support chips](support-chips.md) | Memory management, clock, interrupts and DMA |
| [Embedded processors](embedded-processors.md) | The NS32CG16 and NS32GX32 families |
| [Revisions and errata](errata.md) | Faults in particular revisions |

## Names

**The first chips were renamed.** An NS16032 is an NS32016, and the rest of the set changed in the same way. Old manuals
and boards have the old names {src}`DB16 iv`:

| Old | New | |
|---|---|---|
| NS16032 | NS32016 | processor |
| NS08032 | NS32008 | processor with an 8-bit bus |
| NS16081 | NS32081 | floating point |
| NS16082 | NS32082 | memory management |
| NS16201 | NS32201 | clock |
| NS16202 | NS32202 | interrupts |
| NS16203 | NS32203 | DMA |

The change took effect on 8 May 1984 {src}`DB84 pdf 9, 11`. The NS32032 kept its name.

Texas Instruments' versions begin with TI instead of NS, as in TI32016. It sold them as direct replacements {src}`TI85 pdf 282, 302`.

**In the new numbers,** the last two or three digits give the job. `0xx` is the first generation, `3xx` the second and `5xx` the third:

- **08, 16** and **32**: processors, from the width of their bus
- **81, 82**: FPU and MMU
- **201, 202, 203**: clock, interrupts and DMA

A `C`, as in NS32C016, means {term}`CMOS`. The number after the dash is the fastest clock in MHz: an NS32016-10 runs at up to 10 MHz.

```{toctree}
:hidden:
processors
support-chips
embedded-processors
errata
```
