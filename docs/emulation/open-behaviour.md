# What the manuals leave open

National's manuals call some things undefined, and don't mention others. Programs shouldn't depend on them. But an emulator must do *something*, and to copy the chip is safest.

This is what an NS32016 Rev. K and an NS32081 Rev. D did {evidence}`measured` {src}`PROBE`. Other revisions may differ.

## Integer

| Case | What happened |
|---|---|
| Shift or rotate by 32 or more | The count is taken modulo 32, keeping its sign, at every length. See {insn}`ASHi` |
| Shift a byte by 8 to 31, or a word by 16 to 31 | Everything is shifted out. A rotation goes round again |
| The most negative number ÷ −1 | `QUO` and `DIV` leave it as it was. `REM` and `MOD` give 0. No trap, and no flag changes |
| Division by zero | Traps, and changes no register, memory or flag |
| {insn}`DEIi` when the quotient is one bit too long | No trap. The low half of the quotient, and the right remainder |
| … more than one bit too long | Usually a wrong quotient and remainder. This is [a fault](../instructions/deii.md#a-quotient-that-doesnt-fit), mended in later revisions. There is a rule that gives exactly what the chip leaves |
| {insn}`MEIi` and {insn}`DEIi` with an odd register | The pair of R*n* is R(*n* XOR 1), so `DEIW R2, R1` uses R1 and R0. It is the same at every length |
| {insn}`MEIi` and {insn}`DEIi` to `TOS` | SP doesn't move |
| {insn}`FFSi` when the only 1 bits are below the start | Nothing found: F is set, and the offset becomes 0 |
| {insn}`FFSi` from a start beyond the operand, up to 255 | A base of all ones is found at the start itself, and a base of 1 isn't found |
| {insn}`BICPSRi` and {insn}`BISPSRi` of a double word | In supervisor mode, no trap. The low 16 bits work, and the rest do nothing. In user mode, traps {trap}`ILL` |
| {insn}`ADDR` with a length of byte or word | No trap. Stores the low byte or word of the address |
| Branch on condition 1111 | Never branches |
| `Scondi` on 1110 and 1111 | Stores 1 and 0 |
| {insn}`MOVMi` and {insn}`CMPMi` for more than 16 bytes | Only the low four bits of the encoded length count. `MOVMD` of 6 moves 2 |
| {insn}`MOVSUi` and {insn}`MOVUSi` without an MMU, in supervisor mode | Plain moves. A register operand is an address |

## Bits and fields

| Case | What happened |
|---|---|
| A bit number above 31, in a register | Taken modulo 32, by {insn}`TBITi` and {insn}`EXTi` |
| A field in memory that runs past four bytes | Cut off. {insn}`EXTSi` fills the rest with copies of the last bit it has, and {insn}`INSSi` doesn't write a fifth byte |
| A field that runs off the top of a register | Cut off in the same way. It takes nothing from the next register |

## Addresses

| Case | What happened |
|---|---|
| An address above 2²⁴, for a branch or for data | Wraps round at 24 bits, however it was reached |
| {insn}`ADDR` of one | Gives all 32 bits |
| Displacement beginning `E0` | Not treated specially |
| The top byte of SP, FP, SB and INTBASE | Reads as zero, whatever was loaded |
| An NMI during the handler of another | Taken at once, before the first one's {insn}`RETT` |

## Where the chips differ from the manual

In these cases National does say what should happen, and our chips did something else. Most gave the same answer in two or more runs.

| Case | National | What happened |
|---|---|---|
| {insn}`CHECKi` of a byte or word, when the lower bound is negative and the number isn't | The result is extended with zeros | [The upper bits are wrong](../instructions/checki.md#what-we-learnt-by-measuring), as if the numbers were unsigned |
| `MOVSUB` and `MOVUSB` in user mode | Trap {trap}`ILL` | [Copy the byte](../instructions/movsui.md#what-we-learnt-by-measuring). The word and double word forms do trap |
| {insn}`MOVLF` of infinity or a NaN | Traps as an invalid operation | [Traps as an overflow](../instructions/movlf.md#what-we-learnt-by-measuring) |
| {insn}`MOVLF` of a denormalised number | Traps as an invalid operation | Gives zero with the same sign, and an underflow, which traps only if UEN is set |
| {insn}`TRUNCfi` of −0.75 or −2.75, and {insn}`ROUNDfi` and {insn}`FLOORfi` of −1.75 | Reports an inexact result | [Doesn't](../instructions/truncfi.md#inexact-not-reported) |

The faults that National knew of are under [floating point](#floating-point), or in [Revisions and errata](../chips/errata.md).

## Operands that don't make sense

| Case | What happened |
|---|---|
| A constant as the destination | No trap. The result goes to an address that an earlier operand used, and some instructions crash the machine. [Immediate](../addressing-modes/immediate.md) has the rule, as far as we know it |
| `ADDR` of a constant | Gives the address of the byte after the instruction |
| {insn}`JUMP` and {insn}`JSR` to a register | Jump to the address in it |
| A constant with a scaled index | Read as 0 |
| A scaled index on a scaled index | Only the outer one counted |
| Addressing mode `10011` | [Memory relative](../addressing-modes/memory-relative.md), with PC as its base |
| `MOVSB` with `U/W` equal to 10, and R0 = 0 | Nothing |

The mode fits a pattern. `10000`, `10001` and `10010` use FP, SP and SB, whose numbers in {insn}`SPRi` are 8, 9 and 10. PC would be 11 {evidence}`inferred`. We tried it once.

## Register numbers

`SPRD` takes a number from 0 to 15, and National names only some. None of the rest trapped:

| Number | What it gave |
|---|---|
| 1 to 7 | R1 to R7 |
| 11 | The address of the `SPRD` itself |
| 12, which is CFG on an NS32532 | 8 |

## Undefined operations

| Case | What happened |
|---|---|
| Formats 10, 13, and 16 to 19 | Trap {trap}`UND` |
| Undefined operations in formats 3, 5, 6, 7, 11 and 14 | Trap {trap}`UND` |
| Formats 12 and 15, without the coprocessor | Trap {trap}`UND` |
| {insn}`LMR`, {insn}`SMR`, {insn}`RDVAL` and {insn}`WRVAL`, without an MMU | Trap {trap}`UND`, in user mode too |
| Format 11, operations 0011 and 1001 | Trap {trap}`FPU` |
| Format 6, {insn}`ASHi`, with the length bits 10 | No trap. Shifts a double word |
| Format 7, {insn}`MULi`, the same | No trap, and nothing changes |

## Floating point

| Case | What happened |
|---|---|
| {insn}`MOVLF` of zero | The right result, but the status register shows an underflow. It traps if underflow traps are on |
| {insn}`TRUNCfi`, {insn}`ROUNDfi` and {insn}`FLOORfi` of 1, 3, 5, 7, 101, −1, −2, −3 or −100 | The right result, but wrongly marked inexact |
| … of 0, 2, 4 and 100 | Correct |
| A double in an odd register, as a source | Reads as zero. Nothing traps |
| … as a destination | Nothing is written |

National knew of the first two, and listed them as faults of Rev. D {src}`UI85 pdf 8`. An emulator might offer them as an option. Rounding mode makes no difference to time.

## Faults that we looked for and didn't find

National lists some faults of the NS32016 Rev. N {src}`UI85 pdf 3`. Two of them didn't appear on our Rev. K: wrong addresses from `R3[R4:B]`, and wrong results from shifting `TOS`. We tried four forms of each, 2,000 times.

## Not known

Most of these cases were tried with only one set of values. [Open questions](../open-questions/index.md) lists what is left.

## See also

[Undefined encodings](../encoding/undefined.md), [Chips](../chips/index.md), [Checklist](checklist.md), [Revisions and errata](../chips/errata.md)
