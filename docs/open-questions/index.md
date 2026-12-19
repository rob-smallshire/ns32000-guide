# Open questions

What we don't know yet, and what would settle it. If you can help, please do.

**If you have an Acorn 32016 second processor,** you can run the same tests as we did. [ns32k-probe](https://github.com/rob-smallshire/ns32k-probe#running-a-probe) has the programs, and says how. Results from any chips but ours would be new.

In December 2026 more test programs ran on the Acorn second processor, and answered most of the questions that used to be here. The answers are in [What the manuals leave open](../emulation/open-behaviour.md).

## Behaviour

| Question | Where it matters |
|---|---|
| What does {insn}`FFSi` do from a start of 32 or more? Two tries gave no clear rule | {insn}`FFSi` |
| What do {insn}`BISPSRi` and {insn}`BICPSRi` of a double word do in *user* mode? | {insn}`BISPSRi` |
| Which of {insn}`MOVSUi` and {insn}`MOVUSi`, at which lengths, trap in user mode? `MOVSUB` didn't, and `MOVUSD` did | {insn}`MOVSUi` |
| When does {insn}`TRUNCfi` fail to report an inexact result? It did for −0.75, rounding to nearest | {insn}`TRUNCfi` |
| Do later revisions also leave the wrong upper bits after {insn}`CHECKi`? | {insn}`CHECKi` |
| Does a constant as the destination always write to the last memory address used for an operand? That explains our tests, but we haven't tried it directly | [Immediate mode](../addressing-modes/immediate.md) |

## Times that surprise us

- **`ADDF` to memory** takes 5 to 7 clocks more than we expect. So do the other operations that read and write a number in memory.
- **A short loop over an array** takes 46 clocks an element, when our [best model](../timing/full-model.md) says 51. That is with the loop at an even address. At an odd one the model is right.

- **A loop that National published** takes 1 to 2% less than [the model](../timing/full-model.md#on-someone-elses-chip) says, at every length.

## Instructions that we haven't timed

- **{insn}`RETI`,** and any interrupt
- **{insn}`RETT`** apart from its trap
- **{insn}`WAIT`** and {insn}`SETCFG`
- **Those that need an MMU:** {insn}`LMR`, {insn}`SMR`, {insn}`RDVAL`, {insn}`WRVAL`
- **Those that only later chips have**

[All the measurements](../timing/measurements.md) shows the rest.

## Hardware that we haven't tried

- **Other revisions** of the NS32016 and NS32081. Ours are K and D.
- **An NS32082 MMU.** Everything under [Memory management](../memory-management/index.md) is from manuals.
- **Any other processor:** NS32032, NS32332, NS32532, and the embedded ones. The NS32032 would be the most interesting, as it would show what the bus costs.

## Where documents disagree

- **Breakpoints in the NS32082.** Hunter's manual and National's 1986 databook exchange the meaning of two bits. See [Debugging](../memory-management/debugging.md).
- **The NS32CG160.** National says that it has {insn}`SETCFG`, and the builder of a board says not. See [its page](../instructions/setcfg.md#does-the-ns32cg160-have-it).
- **{insn}`SBITPS`.** National's example sets five bits and shows six.
- **`FFSi`.** National's times allow for the worst case, and ours depend on where the 1 is: see [its page](../instructions/ffsi.md).
- **Displacements.** National first limited the longest to 24 bits, then allowed 30. See [Displacements](../encoding/displacements.md).

## Documents that we would like to see

- The manuals of National's later **GNX** assembler and compilers
- The **monitor manual** for National's development boards
- Sheets like [National's](../chips/errata.md) for any NS32016 before Rev. M
- National's **benchmark report** of August 1983
- Any account of **format 15**'s unexplained bit. See [Custom slaves](../encoding/custom-slaves.md)
- Manuals for **Panos**
