# What the manuals leave open

National's manuals call some things undefined, and don't mention others. Programs shouldn't depend on them. But an emulator must do *something*, and to copy the chip is safest.

This is what an NS32016 Rev. K and an NS32081 Rev. D did {evidence}`measured` {src}`PROBE`. Other revisions may differ.

## Integer

| Case | What happened |
|---|---|
| Branch on condition 1111 | Never branches |
| `Scondi` on 1110 and 1111 | Stores 1 and 0 |
| `DEIW R2, R1` | Uses R1 and R0: the pair of Rn is R(n XOR 1). The quotient goes to R0 |
| `BICPSRD 0`, `BISPSRD 0` | No trap. Reads a constant of four bytes |
| {insn}`MOVMi` and {insn}`CMPMi` for more than 16 bytes | Only the low four bits of the encoded length count. 6 double words move 2 |
| A shift by −32 | As quick as a shift by 0 |
| Branch by more than 2²⁴ | Wraps round at 24 bits |
| Displacement beginning `E0` | Not treated specially |
| Formats 10, 13, and 16 to 19 | Trap {trap}`UND` |

The length of the block was inferred from its timing.

## Floating point

| Case | What happened |
|---|---|
| {insn}`MOVLF` of zero | The right result, but the status register shows an underflow. It traps if underflow traps are on |
| {insn}`TRUNCfi`, {insn}`ROUNDfi` and {insn}`FLOORfi` of 1, 3, 5, 7, 101, −1, −2, −3 or −100 | The right result, but wrongly marked inexact |
| … of 0, 2, 4 and 100 | Correct |
| `MOVL` with an odd register | No trap, and a result that we don't understand |

National knew of the first two, and listed them as faults of Rev. D {src}`UI85 pdf 8`. An emulator might offer them as an option. Rounding mode makes no difference to time.

## Faults that we looked for and didn't find

National lists some faults of the NS32016 Rev. N {src}`UI85 pdf 3`. Two of them didn't appear on our Rev. K: wrong addresses from `R3[R4:B]`, and wrong results from shifting `TOS`. We tried each form only once, and National says only that they *can* happen.

## Not known

[Open questions](../open-questions/index.md) lists what we haven't tested. The most likely to matter:

- Shifts by the length of the operand, or more
- A quotient too large for {insn}`DEIi`
- The most negative number divided by −1
- Constants as destinations

## See also

[Undefined encodings](../encoding/undefined.md), [Chips](../chips/index.md), [Checklist](checklist.md), [Revisions and errata](../chips/errata.md)
