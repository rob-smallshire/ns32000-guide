# Checklist

Details that are easy to overlook when writing an emulator. Each links to the page that explains it.

## Decoding

- [ ] The basic instruction is stored low byte first, but displacements and constants high byte first. [Parts](../encoding/parts.md)
- [ ] Both index bytes come before any displacement. [Parts](../encoding/parts.md)
- [ ] A displacement is relative to the *start* of the instruction, for branches and PC-relative operands alike. [Memory space](../addressing-modes/memory-space.md)
- [ ] Any displacement may be longer than it needs to be. [Displacements](../encoding/displacements.md)
- [ ] The length of a constant is that of its operand, which may differ from the instruction's. [Decoding](../encoding/decoding.md)
- [ ] The register list is reversed for {insn}`RESTORE` and {insn}`EXIT`. [Lists](../encoding/implied-operands.md#lists-of-registers)
- [ ] Undefined formats trap, and so do undefined operations in the others. [Undefined encodings](../encoding/undefined.md)

## Operands

- [ ] Writing a byte or word to a register leaves the rest of it alone. [Registers](../architecture/registers.md)
- [ ] `TOS` pops for a source, pushes for a destination, and does neither if the operand is read and written or used for its address. [Access classes](../addressing-modes/access-classes.md)
- [ ] With two `TOS` operands, the first is dealt with before the second's address is worked out. [Top of stack](../addressing-modes/top-of-stack.md)
- [ ] For an instruction that needs an address, a register *is* the address. [Access classes](../addressing-modes/access-classes.md)
- [ ] Scaled index always needs an address for its base, so `R3[R4:B]` is memory. [Scaled index](../addressing-modes/scaled-index.md)
- [ ] A bit number is signed, 32 bits long, and may point anywhere in memory. In a register, only its low five bits count. [Bits](../guide/bits.md)

## Flags

- [ ] {insn}`CMPi` compares the second operand with the first: {flag}`N` and {flag}`L` are set if the *second* is *less*. [PSR](../architecture/processor-status-register.md)
- [ ] {insn}`ADDi` and {insn}`SUBi` set {flag}`C` and {flag}`F`, but leave Z, N and L alone.
- [ ] Division by zero traps, and changes no flag.
- [ ] {insn}`MOVi`, the logical instructions and the shifts change no flags.
- [ ] {insn}`CMPf` clears L.
- [ ] String instructions set F if `U` or `W` ended them, and {insn}`CMPSi` sets Z, N and L as well.

## Arithmetic

- [ ] {insn}`QUOi` and {insn}`REMi` round towards zero. {insn}`DIVi` and {insn}`MODi` round down. [Dividing integers](../guide/integer-division.md)
- [ ] {insn}`ADDPi` and {insn}`SUBPi` take in and give back the carry.
- [ ] {insn}`MEIi` and {insn}`DEIi` use a pair of registers, with the low half in the even one.
- [ ] {insn}`FFSi` starts at the offset, and gives a bit number counted from bit 0.
- [ ] {insn}`CHECKi` gives a whole double word. On an NS32016 Rev. K its upper bits aren't always what the manual says. [Differences](open-behaviour.md#where-the-chips-differ-from-the-manual)
- [ ] A shift count is taken modulo 32, whatever the length. [Counts](../instructions/ashi.md#counts)

## Control

- [ ] The return address of a trap is that of the instruction that caused it, and not the next, even for {insn}`SVC`. Only a trace trap differs. [Traps](../architecture/traps.md)
- [ ] {insn}`CXP` and {insn}`RXP` save and load MOD and SB. [Modules](../architecture/modules.md)
- [ ] {insn}`RETT` and {insn}`RETI` load SB again from the module descriptor.
- [ ] There are two stack pointers, and the S flag chooses. Traps always use the interrupt stack.
- [ ] String instructions can be interrupted between elements, and then run again.
- [ ] The FPU's instructions trap if {insn}`SETCFG` hasn't turned it on.

## The FPU

- [ ] A double uses two registers on the NS32081, with the low half in the even one. [FPU registers](../floating-point/registers.md)
- [ ] There are no infinities, NaNs or denormals as results. As operands they trap. [Numbers](../floating-point/numbers.md)
- [ ] An underflow gives zero, unless its trap is turned on.
- [ ] {insn}`FLOORfi`, {insn}`TRUNCfi` and {insn}`ROUNDfi` differ for negative numbers and halves.
- [ ] Single precision must be calculated *in* single precision, with one rounding.

## The machine

- [ ] Addresses have 24 bits on an NS32016, and wrap round, but {insn}`ADDR` keeps all 32. [Memory space](../addressing-modes/memory-space.md#addresses-beyond-24-bits)
- [ ] Memory that isn't there must behave as it does on the board.
- [ ] After a reset, execution starts at address 0, so a ROM must appear there. Some boards move it away afterwards. [Registers](../architecture/registers.md)

## See also

[Test data](test-data.md), [What the manuals leave open](open-behaviour.md), [Effects of every instruction](../instructions/effects.md)
