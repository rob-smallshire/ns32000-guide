# Revisions and errata

The early chips had faults, and went through many revisions. National told its customers about them in sheets, one for each revision of each chip. This page draws on a collection of them from February 1989 {src}`BUGS89`, and on an earlier set from August 1985 {src}`UI85`.

The revision is a letter marked on the package.

## NS32016

"Yes" means that National's sheet for that revision lists the fault. M's sheet is from 1985 and the rest from 1987, so faults found between the two may be missing from M's.

| Fault | Avoid it by | M | N | R | S |
|---|---|---|---|---|---|
| A floating-point constant as the source of {insn}`FLOORfi`, {insn}`ROUNDfi` or {insn}`TRUNCfi`, from double precision to a byte or word, stops the machine for good | Loading it into a register first | Yes | Yes | | |
| {insn}`CMPf` with a reserved operand may stop the machine, or trap to the wrong place | Not comparing infinities and NaNs | Yes | Yes | | |
| {insn}`ASHi` and {insn}`LSHi` of a word or double word in `TOS` may shift by the wrong amount | Writing `0(SP)` | Yes | Yes | | |
| {insn}`DEIi` may give a wrong result if the quotient is too long [by more than one bit](../instructions/deii.md#a-quotient-that-doesnt-fit) | Testing the high half first | Yes | Yes | | |
| {insn}`RETT` may restore the wrong MOD, if there are wait states or DMA | Putting it at an even address | Yes | Yes | | |
| A request for DMA at certain moments may stop the machine | Synchronising it | Yes | Yes | | |
| {insn}`EXTSi` and {insn}`FFSi` may go wrong if their base is a register or `TOS` with a [scaled index](../addressing-modes/scaled-index.md), as in `R2[R3:B]` | Writing `0(R2)[R3:B]` | Yes | Yes | Rarely | Rarely |
| At 10 MHz, an address from H'FFFF80 up may reach the bus wrong | Not using them | Yes | Yes | Some | |
| {insn}`ADDR`, {insn}`CHECKi` and {insn}`CVTP` may get a wrong address from `R3[R4:B]`, after an instruction that reads and writes an operand | Writing `0(R3)[R4:B]` | | Yes | | |
| An [abort](../memory-management/aborts.md) on the second operand of {insn}`MULi`, {insn}`MEIi`, {insn}`DEIi` or {insn}`LPRi` may trap to the wrong place | | | Yes | | |
| An interrupt and an abort together may damage the saved PSR, or put it in the wrong place | Synchronising the interrupt signals | | Yes | | |
| Above 40 °C, one NMI may be taken twice | | | Yes | | |
| A page fault while {insn}`RDVAL` or {insn}`WRVAL` works out its address leaves the processor and the MMU out of step | Touching the address first | | Yes | Yes | Yes |

Sources: M {src}`BUGS89 pdf 8-10`, N {src}`BUGS89 pdf 11-14` {src}`UI85 pdf 2-4`, R {src}`BUGS89 pdf 15`, S {src}`BUGS89 pdf 20-21`.

On R and S the {insn}`EXTSi` fault appears only if an earlier write is still waiting for the bus, for example because of DMA. The R parts with the 10 MHz fault are those made before week 20 of 1986.

**Most of the rest share that fault.** National also lists it for the NS32C016, NS32032, NS32C032 and NS32CG16 {src}`BUGS89 pdf 23-25, 33-37`.

**So Rev. R is the first that a program can nearly trust.** If you have a choice, take an R, an S or an NS32C016.

The fixes may have cost a few clocks: on the Rev. R that we timed, the instructions fixed are among the few that are slower than on our Rev. K. See [Chip revisions](../timing/revisions.md).

### Our Rev. K

It is older than any that National's sheets cover, so we can only try:

| Fault | On Rev. K |
|---|---|
| {insn}`DEIi`, with a quotient that is too long | Yes {evidence}`measured` |
| Addresses from `R3[R4:B]` | Not seen. We tried four forms of {insn}`ADDR` after an `ADDD` to memory, 2,000 times {evidence}`measured` {src}`PROBE` |
| Shifts in `TOS` | Not seen. The same, with {insn}`ASHi` and {insn}`LSHi` of a double word {evidence}`measured` {src}`PROBE` |
| The others | Not tried |

It also does two things that National's manual says it shouldn't, and that no sheet mentions {evidence}`measured` {src}`PROBE`:

- {insn}`CHECKi` of a byte or word may leave [the wrong upper bits](../instructions/checki.md#what-we-learnt-by-measuring), if the lower bound is negative.
- `MOVSUB` and `MOVUSB` [don't trap in user mode](../instructions/movsui.md#what-we-learnt-by-measuring).

Rev. K also limits {insn}`MOVMi` and {insn}`CMPMi` in a way of its own: see [What the manuals leave open](../emulation/open-behaviour.md).

## NS32032, NS32CG16 and NS32532

- **NS32032 Rev. F1** has most of the NS32016 Rev. M's faults. {insn}`MOVif` from a byte also goes wrong: use a longer integer. The sheet for Rev. G lists neither {src}`BUGS89 pdf 30-35`.
- **NS32CG16 Rev. A** may leave an interrupt waiting until the end of {insn}`EXTBLT`, if the rectangle is one word wide {src}`BUGS89 pdf 25`.
- **NS32CG16 Rev. B** gives wrong results from {insn}`BBSTOD` if there is a shift, more than two words in a line, and a clock above 7.5 MHz. National's remedy is to halve the clock around it {src}`BUGS89 pdf 27`.
- **NS32532 Rev. A1** had 24 listed faults. {insn}`BSR` might run twice, and a conditional branch might go to the wrong place {src}`BUGS89 pdf 40-42`. By Rev. B3 there were six {src}`BUGS89 pdf 51`.

## NS32081

| Fault | D | E | F | H | Seen on our Rev. D? | On our Rev. E? |
|---|---|---|---|---|---|---|
| {insn}`MOVLF` of zero marks an underflow, and traps if that trap is on | Yes | | | | Yes {evidence}`measured` | No {evidence}`measured` |
| {insn}`ROUNDfi`, {insn}`TRUNCfi` and {insn}`FLOORfi` mark some whole numbers as inexact | Yes | | | | Yes {evidence}`measured` | No {evidence}`measured` |
| It forgets what it was doing if the processor pauses for 10 ms while passing operands, as a long burst of DMA might cause | Yes | | | | Not tried | Not tried |
| After an abort on the last part of an operand, the instruction goes wrong when repeated, unless the handler does {insn}`SFSR` first | Yes | Yes | | | Can't be, without an MMU | Can't be |
| A result that is both too small and inexact may be wrong, if UEN is 0 and IEN is 1 | Yes | Yes | Yes | | Not tried | Not tried |

Sources: {src}`BUGS89 pdf 68-77` {src}`UI85 pdf 8`. The Rev. E was on a second board, at 10 MHz {src}`PROBE`: so the sheets are right that Rev. E fixed the first two. It is also a little slower: see [Chip revisions](../timing/revisions.md).

Our Rev. D does two more things that the sheets don't mention {evidence}`measured` {src}`PROBE`. {insn}`MOVLF` [doesn't recognise reserved operands](../instructions/movlf.md#what-we-learnt-by-measuring), and
conversions to an integer of a few negative numbers, such as {insn}`TRUNCfi` of −0.75, [aren't reported as inexact](../instructions/truncfi.md#inexact-not-reported). We haven't tried either on the Rev. E.

**The TT field is set after every instruction,** whether it traps or not. This was an error in the manual, and not a fault {src}`UI85 pdf 9`. See the [FSR](../floating-point/registers.md#trap-type).

## NS32381

| Fault | B | B2 | C |
|---|---|---|---|
| {insn}`DIVf` may give a wrong result | Yes | | |
| {insn}`SCALBf` stops the machine if the number to scale is zero, and the power is between −1 and 1 | Yes | Yes | |
| {insn}`POLYf` marks an underflow if it multiplies by zero, and traps if that trap is on | | Yes | |
| {insn}`POLYf` **stops the machine** if it multiplies by zero | | | Yes |
| {insn}`DOTf` and {insn}`POLYf` may fail to mark an inexact result | Yes | Yes | Yes |

Source: {src}`BUGS89 pdf 78-84`.

**Another was found in 2026.** The author of cpu-ns32k.net found that {insn}`DOTf` and {insn}`POLYf` round some results grossly wrongly, for example to 3 instead of 2, on parts as late as D/10 {src}`CPUNS32K`. It isn't in National's sheets. The same may be true of the NS32181, which has the same circuit {evidence}`inferred`.

So for code that must be right on any NS32381, use {insn}`MULf` and {insn}`ADDf` instead of those two.

## NS32082

| Fault of Rev. L | Source |
|---|---|
| Breakpoints can't be relied on | {src}`UI85 pdf 6` |
| The M bit in page tables must be set by software and left set | {src}`UI85 pdf 6` |
| PF0, PF1, SC and the trace of non-sequential instructions have been withdrawn | {src}`UI85 pdf 7` |

Breakpoints on physical addresses still couldn't be relied on in Rev. M {src}`BUGS89 pdf 89`.

Manuals before 1985 describe the withdrawn registers, and so do some later books. National's own debugger and test programs use them. See [MMU registers](../memory-management/registers.md).

## Clock

The slowest clock for the processor, MMU and FPU is 4 MHz, and not 200 kHz as the first data sheets said {src}`UI85 pdf 5`. For 10 MHz parts of the NS32016 Revs. R and S it is 6 MHz {src}`BUGS89 pdf 16, 21`.

## Other revisions

Of those before M we know little. Sophie Wilson of Acorn recalled that the NS32016 had reached Rev. J by April 1985, and still wasn't right {src}`WILSON12 23`. If you have a sheet like
National's for an earlier one, we'd be glad to see it.

## See also

[What the manuals leave open](../emulation/open-behaviour.md), [Aborts](../memory-management/aborts.md), [Floating-point exceptions](../floating-point/exceptions.md)
