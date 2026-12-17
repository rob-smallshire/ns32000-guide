# Revisions and errata

The early chips had faults, and went through many revisions. Those known come from one document, in which National describes the revisions being sold in August 1985 {src}`UI85`.

The revision is a letter marked on the package.

## NS32016 Rev. N

| Fault | Avoid it by | Source |
|---|---|---|
| A floating-point constant as the source of {insn}`FLOORfi`, {insn}`ROUNDfi` or {insn}`TRUNCfi`, from double precision to a byte or word, stops the machine for good | Loading it into a register first | {src}`UI85 pdf 2` |
| {insn}`CMPf` with a reserved operand may stop the machine, or trap to the wrong place | Not comparing infinities and NaNs | {src}`UI85 pdf 2` |
| An [abort](../memory-management/aborts.md) on the second operand of {insn}`MULi`, {insn}`MEIi`, {insn}`DEIi` or {insn}`LPRi` may trap to the wrong place | | {src}`UI85 pdf 2` |
| An interrupt and an abort together may damage the saved PSR, or put it in the wrong place | Synchronising the interrupt signals | {src}`UI85 pdf 3` |
| {insn}`ADDR`, {insn}`CHECKi` and {insn}`CVTP` may get a wrong address from `R3[R4:B]`, after an instruction that reads and writes an operand | Writing `0(R3)[R4:B]` | {src}`UI85 pdf 3` |
| {insn}`ASHi` and {insn}`LSHi` of a word or double word in `TOS` may shift by the wrong amount | Writing `0(SP)` | {src}`UI85 pdf 3` |
| {insn}`RETT` may restore the wrong MOD, if there are wait states or DMA | Putting it at an even address | {src}`UI85 pdf 4` |
| A request for DMA at certain moments may stop the machine | Synchronising it | {src}`UI85 pdf 4` |
| Above 40 °C, one NMI may be taken twice | | {src}`UI85 pdf 4` |

**Our Rev. K** doesn't seem to have the two faults with `R3[R4:B]` and `TOS`. We tried four forms of each, 2,000 times, and every result was right {evidence}`measured` {src}`PROBE`. They were {insn}`ADDR` after an `ADDD`
to memory, and {insn}`ASHi` and {insn}`LSHi` of a double word.

Rev. K also limits {insn}`MOVMi` and {insn}`CMPMi` in a way of its own: see [What the manuals leave open](../emulation/open-behaviour.md).

## NS32081 Rev. D

| Fault | Seen by us? | Source |
|---|---|---|
| {insn}`MOVLF` of zero marks an underflow, and traps if that trap is on. Mended in Rev. E | Yes {evidence}`measured` | {src}`UI85 pdf 8` |
| {insn}`ROUNDfi`, {insn}`TRUNCfi` and {insn}`FLOORfi` mark some whole numbers as inexact | Yes {evidence}`measured` | {src}`UI85 pdf 8` |
| After an abort on the last part of an operand, the instruction goes wrong when repeated, unless the handler does {insn}`SFSR` first | Can't be tested without an MMU | {src}`UI85 pdf 8` |

**The TT field is set after every instruction,** whether it traps or not. This was an error in the manual, and not a fault {src}`UI85 pdf 9`. See the [FSR](../floating-point/registers.md#trap-type).

## NS32082 Rev. L

| Fault | Source |
|---|---|
| Breakpoints can't be relied on | {src}`UI85 pdf 6` |
| The M bit in page tables must be set by software and left set | {src}`UI85 pdf 6` |
| PF0, PF1, SC and the trace of non-sequential instructions have been withdrawn | {src}`UI85 pdf 7` |

Manuals before 1985 describe the withdrawn registers, and so do some later books. National's own debugger and test programs use them. See [MMU registers](../memory-management/registers.md).

## Clock

The slowest clock for the processor, MMU and FPU is 4 MHz, and not 200 kHz as the first data sheets said {src}`UI85 pdf 5`.

## Other revisions

We know little of the rest. Sophie Wilson of Acorn recalled that the NS32016 had reached Rev. J by April 1985, and still wasn't right {src}`WILSON12 23`. If you have a sheet like
National's for another revision, we'd be glad to see it.

## See also

[What the manuals leave open](../emulation/open-behaviour.md), [Aborts](../memory-management/aborts.md), [Floating-point exceptions](../floating-point/exceptions.md)
