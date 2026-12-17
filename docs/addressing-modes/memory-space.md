# Memory space

The operand is in memory, at the address in one of four dedicated registers plus a {term}`displacement`. Each
register stands for one of the places where a program keeps things:

| Name | Syntax | Encoding | Holds |
|---|---|---|---|
| Frame memory | `8(FP)` | `11000` | A procedure's parameters and local variables |
| Stack memory | `8(SP)` | `11001` | Values pushed on the stack |
| Static memory | `8(SB)` | `11010` | A module's own variables |
| Program memory | `*+8` | `11011` | Code, and constants stored among it |

Each takes one [displacement](../encoding/displacements.md) of 1, 2 or 4 bytes. This leaves the eight general registers free
for calculations.

```{address-sum}
FP | H'0000FF00
displacement | - 4
address | H'0000FEFC
operand | operand
```

## Frame memory

`ENTER` sets the frame pointer, FP, at the start of a procedure. Local variables then lie below it, at negative
displacements, and the parameters above it, at positive ones:

```{example} ADDD 8(FP), -4(FP)
Add a parameter to a local variable.
```

## Stack memory

SP moves whenever something is pushed or popped, so an item's displacement changes too. Frame memory doesn't have that
problem.

SP means the stack in use: the user stack or the interrupt stack, as the {flag}`S` flag selects. Its value is taken
at the *start* of the instruction, even if another operand pushes or pops {src}`ISR 4-25`:

```{example} MOVD 4(SP), TOS
Push a copy of the second double word on the stack. The address is worked out before SP moves.
```

## Static memory

The static base, SB, points to the current module's variables. `CXP` and `RXP` change it as they go from one module to
another.

## Program memory

`*` is the address of the **first byte of the current instruction**, not of the next one {src}`ISR 4-25`. An assembler
works out the displacement from a label, so you rarely write `*` yourself. The code still works if it is moved, as long as
its data moves with it.

## Cost

All four cost the same as [register relative](register-relative.md#cost) {evidence}`measured`:

```{timings}
3 m-fp0 | MOVD 0(FP), R0 | Frame, even address
3 m-sp0 | MOVD 0(SP), R0 | Stack, even address
3 m-sb0 | MOVD 0(SB), R0 | Static, even address
3 m-sb1 | MOVD 1(SB), R0 | Static, odd address
3 m-pc0 | MOVD buf1+0, R0 | Program, even address, 4-byte displacement
```

## Addresses beyond 24 bits

The NS32016 has 24 address lines, so it can reach 16 MB. If an address comes to more, the top byte is ignored, and it wraps round to the beginning. That is so for loads and stores, whether the excess comes from a
register, a displacement or a scaled index {evidence}`measured`. Nothing traps. Registers still hold all 32 bits, and {insn}`ADDR` gives them all.

Don't keep flags in the top byte of a pointer to save space. A later processor, with 32 bits of address, would use them.

## Uses and pitfalls

- **Put the busiest variables nearest the register.** Displacements from -64 to 63 take one byte. That covers 16 double
  words below FP.
- **If SB is even, keep its variables at even displacements.** An odd address costs another {term}`bus cycle`.

## See also

[Memory relative](memory-relative.md), [top of stack](top-of-stack.md), {insn}`ENTER`, {insn}`CXP`
