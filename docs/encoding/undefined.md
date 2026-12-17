# Undefined encodings

Many patterns of bits aren't instructions. The processor takes the trap {trap}`UND` for most of them {src}`32C032DS pdf 61`. A disassembler should say so, and not guess.

## Whole formats

| First byte | Format | |
|---|---|---|
| `7E` | 10 | |
| `9E` | 13 | |
| `5E` | 16 | |
| `DE` | 17 | |
| `8E` | 18 | Except on the NS32GX320 |
| `06` `26` `46` ... `E6` | 19 | |
| `FE` | 12 | Without an NS32381 or similar |
| `16` `36` ... `F6` | 15 | Some, or all if the `C` bit isn't set by {insn}`SETCFG`. See [custom slaves](custom-slaves.md) |

We tried `7E`, `9E`, `5E`, `DE`, `8E`, all of format 19, and `16` and `B6` of format 15, on an NS32016 Rev. K. All trapped {evidence}`measured`.

## Codes within a format

Each of the [formats](formats.md) has values of `op` that aren't in its table. National says that these trap too.
On an NS32016 Rev. K we tried all of those below, except that in format 14 we tried only 0100, 1001 and 1111. Every one trapped {evidence}`measured`.

| Format | Unused `op` |
|---|---|
| 3 | 1000, and all that end in 1 |
| 5 | 0100 to 1111, except on the NS32CG16 family |
| 6 | 0100, 1010 |
| 7 | 1010 |
| 11 | 0011, 0110, 0111, 1001, 1010, 1011, 1110, 1111. Two of these, 0011 and 1001, go to the FPU, which refuses them, and cause {trap}`FPU` |
| 14 | 0100 to 1111, except 1001 on the NS32532 |

## Operands that don't make sense

National calls these undefined, which isn't a promise of a trap {src}`ISR 4-5, 4-27`:

- A constant as a destination, or where an instruction needs an address
- Addressing mode `10011`
- Scaled index with a constant or another scaled index as its base
- A string instruction with `U/W` equal to 10
- {insn}`LPRi`, {insn}`SPRi`, {insn}`LMR` or {insn}`SMR` with a reserved register number

None of them traps on an NS32016 Rev. K, except as its page says. [What the manuals leave open](../emulation/open-behaviour.md#operands-that-dont-make-sense) has what it did.

## Undefined, but we know what happens

On an NS32016 Rev. K and an NS32081 Rev. D {evidence}`measured`:

| | |
|---|---|
| Branch on condition 1111, "never" | Never branches |
| `Scondi` with 1110 or 1111 | Stores 1 or 0 |
| {insn}`MEIi` and {insn}`DEIi` with an odd register | Uses the pair that contains it, with the halves exchanged |
| {insn}`BICPSRi` and {insn}`BISPSRi` of a double word | No trap. The low 16 bits work |
| Branch by more than 2²⁴ | The address wraps round at 24 bits |
| A double-precision operand in an odd register, on an NS32081 | No trap. It reads as zero, and nothing is written to it |

A program shouldn't rely on any of these. An emulator might copy them.

## See also

[Map of the first byte](first-byte.md), [Traps and interrupts](../architecture/traps.md), [Open questions](../open-questions/index.md)
