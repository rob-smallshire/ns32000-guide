# Embedded processors

From 1987 National turned towards printers, fax machines and telephones. These chips put more of the system on one die, add instructions for graphics or signals, and
leave out memory management.

## With an NS32016 at heart

| Chip | Adds | Leaves out |
|---|---|---|
| NS32CG16 | [Graphics instructions](../guide/graphics.md), clock generator | MMU, {insn}`MOVSUi`, {insn}`MOVUSi`, custom slaves |
| NS32CG160 | The same, with a blitter, hardware multiplier, two DMA channels, three timers and an interrupt controller | The same |
| NS32FX16 | Graphics, with a signal-processing module | The same |
| NS32FX161, FX164, FV16 | The same, with a module that runs its own programs | The same |
| NS32AM162, AM163 | Graphics except {insn}`EXTBLT`, with a module for voice | Also external mode, {insn}`CXP`, {insn}`RXP`, {insn}`CXPD`, {insn}`CBITIi`, {insn}`SBITIi` and floating point |

Sources: {src}`32CG16DS pdf 1` {src}`32CG160DS pdf 1` {src}`32FX16DS pdf 10` {src}`32FX161DS pdf 42` {src}`32AM16DS pdf 23`.

**CFG means something else here.** The C and M bits slow the clock to save power {src}`32CG16DS pdf 8`. A program for an NS32016 with an MMU that sets M would slow the chip down.

**The NS32CG160 has one more bit,** DE, for quicker interrupts. {insn}`SETCFG` sets it, according to National. [Someone who has built a board](../instructions/setcfg.md#does-the-ns32cg160-have-it) says otherwise.

**The signal-processing modules aren't part of the instruction set.** They are worked by writing to memory. The later ones have a command language of their own, which this guide doesn't cover.

## With an NS32532 at heart

| Chip | Adds | Leaves out |
|---|---|---|
| NS32GX32 | | MMU. {insn}`CINV` remains, for the caches |
| NS32GX320 | Four [signal-processing instructions](../instructions/cmacd.md), a DMA controller, timers and an interrupt controller | The same |

Sources: {src}`32GX32DS pdf 1` {src}`32GX320DS pdf 1`.

## Writing for them

- {insn}`SETCFG` with `M` is wrong on all of them.
- National's assemblers and panasm need to be told which chip is meant: see [panasm](../software/panasm.md).
- We haven't measured any of these.
- They can still be built with. John Coffman's board of 2020 has an NS32CG160 with an NS32181 and 1 MB of static RAM {src}`COFFMAN`.

## See also

[Graphics](../guide/graphics.md), {insn}`BBOR`, {insn}`MULWD`, [Undefined encodings](../encoding/undefined.md)
