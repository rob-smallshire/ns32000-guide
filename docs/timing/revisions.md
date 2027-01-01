# Chip revisions

The timings in this guide were measured on an NS32016 Rev. K with an NS32081 Rev. D. We have since timed a second
board, at 10 MHz, with an NS32016 Rev. R and an NS32081 Rev. E {src}`PROBE`. Most instructions take exactly the same
number of clocks on both. A few don't, and this page lists them.

All the figures are clocks for each instruction, in a long run of the same one, measured on the Rev. R board and set
against what the Rev. K board took {evidence}`measured`. The difference between the two boards themselves has been taken
out: both have memory without {term}`wait states <wait state>` and the same refresh, counted in clocks (see
[Acorn's board](../systems/acorn-32016.md#a-10-mhz-board)).

## The same on both

These took the same time on both, to a tenth of a clock or better:

- moving, adding, comparing and the other simple instructions, with operands anywhere;
- every addressing mode;
- branches, calls, returns and traps;
- {insn}`MULi`, {insn}`QUOi`, {insn}`DIVi` and the other integer multiplies and divides, the shifts, and {insn}`FFSi`;
- bit fields and the other bit instructions;
- {insn}`MOVMi` and {insn}`CMPMi`, which keep the bus just as busy as the string instructions below.

## Slower on the NS32016 Rev. R

| Instruction | Extra clocks |
|---|---|
| {insn}`SKPSi` of bytes or words | 3 to 3.5 an element |
| {insn}`CMPSi` of bytes or words, {insn}`CMPST` | 2.5 an element |
| {insn}`MOVST` | 2.2 an element |
| {insn}`SKPSi` of double words, {insn}`MOVSi` of double words with an option | 2 to 2.3 an element |
| {insn}`MOVSi` of bytes or words, {insn}`SKPST` | 1.2 to 1.9 an element |
| {insn}`MOVSi` and {insn}`CMPSi` of double words | 1 to 1.7 an element |
| {insn}`DEIi` | 2, whatever the operands |
| {insn}`MEIi` | 1, whatever the operands |
| {insn}`CHECKi` | 2 to 3 |
| {insn}`SAVE`, {insn}`RESTORE`, {insn}`ENTER`, {insn}`EXIT` | 0.5 to 2.6 *fewer* |

The string instructions' extra time is almost all in the loop over the elements. With a count of zero, most take less
than half a clock longer than on a Rev. K, and {insn}`CMPSi` about 2. An option, such as U or W, makes no difference. {insn}`SKPSB`'s extra comes in pairs of bytes:
it grows at each even count, and hardly at the odd ones.

## Slower with the NS32081 Rev. E

Every floating-point instruction takes a little longer, by an amount that depends on what it does, not on its
operands:

| Instruction | Extra clocks |
|---|---|
| {insn}`MOVf`, {insn}`NEGf`, {insn}`ABSf`, {insn}`MOVif`, {insn}`LFSR`, {insn}`SFSR`, to a register | about 1 |
| The same, to memory | about 0 |
| {insn}`ADDf`, {insn}`SUBf`, {insn}`MULf`, {insn}`DIVf` | about 2, up to 3.6 for {insn}`DIVL` |
| {insn}`ROUNDfi`, {insn}`TRUNCfi` | about 3 |
| {insn}`FLOORfi` | 3 to 7 |
| {insn}`CMPf` | about 6 |

**We can't say which chip is the cause.** The processor and the FPU work together on every one of these, so the
extra could be the FPU's, or the Rev. R processor's side of their conversation. Only a Rev. R with a Rev. D, or a
Rev. K with a Rev. E, would tell.

**A clue points to the processor.** Several of the instructions that are slower with the Rev. R are ones whose faults
National lists as [fixed in Rev. R](../chips/errata.md#ns32016): {insn}`DEIi` with a quotient that doesn't fit,
{insn}`CHECKi` with a scaled index, {insn}`CMPf` with a reserved operand, and {insn}`FLOORfi`, {insn}`ROUNDfi` and
{insn}`TRUNCfi` of a constant {src}`BUGS89 pdf 8-15`. Those of {insn}`CMPf` and the conversions, the most expensive of
the floating-point costs, were faults of the processor. So the fixes may be what cost the clocks, and then the Rev. R
pays them with any FPU {evidence}`inferred`. The string instructions, {insn}`MEIi` and the simple floating-point
instructions have no such fault to explain them.

The Rev. E doesn't have the [faults of the Rev. D](../chips/errata.md#ns32081) in {insn}`MOVLF`, {insn}`ROUNDfi`,
{insn}`TRUNCfi` and {insn}`FLOORfi`.

## Divisions

On the Rev. K, some operands of {insn}`QUOD` and {insn}`MOVif` take a clock or so longer than others. On the Rev. R,
{insn}`QUOD`'s time varies by up to 1.4 clocks, between three values, with no pattern that we could find in the
dividend or the divisor. {insn}`MOVDF` steps as on the Rev. K, at 8,192. Such small differences don't matter to a
program, but an emulator that copies them should know which chip it copies.

## In the model

The [full model](full-model.md) takes the revisions as a parameter: one table of changes to its clocks for each
NS32016, and one for each pair of NS32016 and NS32081 {evidence}`modelled`. Fitted to 2,900 different loops on the
Rev. R board, the changes take the model's mean error there from 2.0% to 0.7%, about what it is on the Rev. K board.
The clock rate belongs to the board, not the chips: the model counts clocks.

## What we haven't measured

- Any revision but these four. National's fault lists name Revs. M, N, R and S of the NS32016 and Revs. D to H of
  the NS32081 (see [Revisions and errata](../chips/errata.md)).
- The NS32201 clock chip's revision, on either board.
- Whether the Rev. E has the two oddities of our Rev. D that no fault list mentions.

## See also

[Revisions and errata](../chips/errata.md), [Adapting to a board](boards.md), [The full model](full-model.md)
