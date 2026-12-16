# The NS32000 Guide

A guide and reference to National Semiconductor's NS32000 family: the NS32016 and its relatives,
the NS32081 floating-point unit, the NS32082 memory management unit, and the computers built
around them.

:::{admonition} This is a prototype
:class: note
Eight pages are written, to settle the design: {insn}`ADDi`, {insn}`MOVi`, {insn}`DIVf`, {insn}`FFSi`,
[Operations, flags and traps](instructions/effects.md),
[Register relative](addressing-modes/register-relative.md), the [cost model](timing/cost-model.md) and the
[Processor Status Register](architecture/processor-status-register.md). Other sections hold
only a plan of what belongs there.
:::

## Where to start

**To write software,** begin with the [guide](guide/index.md), then keep the
[instructions](instructions/index.md) and [addressing modes](addressing-modes/index.md) to hand.

**To analyse old software,** you'll want [encoding](encoding/index.md),
[software](software/index.md) and [systems](systems/index.md).

**To build an emulator,** start at [emulation](emulation/index.md), then [timing](timing/index.md).

## How we know

Technical claims carry a mark saying where they come from:

| Mark | Meaning |
|---|---|
| {evidence}`documented` | National Semiconductor says so, at the place cited |
| {evidence}`measured` | We saw it on real hardware: one NS32016 Rev. K and one NS32081 Rev. D |
| {evidence}`modelled` | Our timing model calculates it. The model is fitted to the measurements |
| {evidence}`inferred` | Our conclusion from the evidence given |

Other chip revisions may behave differently from the ones we measured.

```{toctree}
:hidden:
:caption: Learn
guide/index
history/index
```

```{toctree}
:hidden:
:caption: The processor
architecture/index
addressing-modes/index
instructions/index
encoding/index
floating-point/index
memory-management/index
timing/index
```

```{toctree}
:hidden:
:caption: Chips and systems
chips/index
systems/index
software/index
emulation/index
```

```{toctree}
:hidden:
:caption: Supporting material
glossary/index
references/index
bibliography/index
open-questions/index
credits/index
```
