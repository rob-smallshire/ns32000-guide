# Registers and status

## F0 to F7

The FPU has eight registers of 32 bits. One holds a single-precision number. A pair holds a double, named by its even register:

```{memory-picture} A double in F2
F3 | high half, with the sign and exponent | operand0
F2 | low half | operand1
```

So `ADDL F2, F0` uses F0 to F3. There is room for eight singles or four doubles {src}`ISR 2-11`.

**These aren't the general registers.** A floating-point operand can be in F0 to F7 or in memory, and an integer operand can be in R0 to R7 or in memory. In the machine code both have the
same three-bit number. The instruction decides which is meant, so `MOVDF R1, F1` uses two different registers.

There is no instruction to copy bits straight from an F register to an R register. Go through memory, such as the stack.

### Odd registers and doubles

Don't use an odd register for a double on an NS32081. Nothing traps, but on a Rev. D {evidence}`measured`:

- As a source, it reads as **zero**. `MOVL F1, F2` clears F2 and F3.
- As a destination, **nothing is written**. `MOVL F0, F3` changes no register.

On the NS32381 and later, each register is 64 bits wide, and any of them can hold a double. They are then called L0 to L7. F0 and F1 are the halves of L0, F2 and F3 of L2, and so on,
so programs for the NS32081 still work. L1, L3, L5 and L7 are new {src}`32381DS pdf 6`. Many
assemblers still write them F0 to F7, as the instruction's length says which is meant.

## The status register

The FSR holds settings and records what has happened {src}`ISR 2-12`.

```{bit-fields} The floating-point status register, bits 15 to 0
SWF | 7 | reserved
RM | 2 | operand0
IF | 1 | operand1
IEN | 1 | operand2
UF | 1 | operand1
UEN | 1 | operand2
TT | 3 | operand3
```

| Field | Bits | Meaning |
|---|---|---|
| TT | 0 to 2 | The exception found by the last instruction, or 0. See [below](#trap-type) |
| UEN | 3 | If set, underflow traps. If clear, the result is zero |
| UF | 4 | Set by any underflow, and stays set |
| IEN | 5 | If set, an inexact result traps. If clear, it is rounded |
| IF | 6 | Set by any inexact result, and stays set |
| RM | 7 to 8 | How to round. See [below](#rounding) |
| SWF | 9 to 15 | Kept for software. The FPU ignores it |

Bits 16 to 31 don't exist on the NS32081. [Later FPUs](fpus.md) use some.

After reset the FSR is all zeros: round to nearest, with both optional traps off.

Use {insn}`SFSR` to read it and {insn}`LFSR` to change it. Change only the fields that you mean to, and leave the rest as they were.

### Trap type

| TT | Meaning | Traps |
|---|---|---|
| 0 | No exception | |
| 1 | Underflow: too small | If UEN is set |
| 2 | Overflow: too large | Always |
| 3 | Division by zero | Always |
| 4 | Illegal instruction | Always |
| 5 | Invalid operation: a reserved operand, or 0 ÷ 0 | Always |
| 6 | Inexact: had to be rounded | If IEN is set |

Every instruction except `LFSR` and `SFSR` sets TT, whether or not it traps {src}`ISR 2-14`. So read it straight away.

## Rounding

Most results need more digits than there is room for. RM chooses which neighbour to take {src}`ISR 2-13`:

| RM | Round | 2.5 units | −2.5 units |
|---|---|---|---|
| 0 | To the nearest. A tie goes to the even one | 2 | −2 |
| 1 | Towards zero | 2 | −2 |
| 2 | Up, towards positive infinity | 3 | −2 |
| 3 | Down, towards negative infinity | 2 | −3 |

The examples take a "unit" as the last place of the result. Mode 0 is the most accurate, and what programs nearly always want.

Modes 2 and 3 are for interval arithmetic: work out a sum both ways, and the true answer lies between.

The mode doesn't affect {insn}`ROUNDfi`, {insn}`TRUNCfi` or {insn}`FLOORfi`, which each have their own rule. Nor does it change the time {evidence}`measured`.

Once you have the FSR in R0, change the mode to *n* with:

```
        INSSW   R1, R0, 7, 2    ; R1 = the mode, 0 to 3
```

## Saving the registers

The processor doesn't save floating-point registers for you. {insn}`SAVE` and {insn}`ENTER` can't either. To save all eight and the status:

```
        SFSR    TOS
        MOVL    F0, TOS
        MOVL    F2, TOS
        MOVL    F4, TOS
        MOVL    F6, TOS
```

`MOVf` never traps on what it carries, so this is safe whatever they hold. An NS32381 needs L1, L3, L5 and L7 as well.

## See also

[Numbers](numbers.md), [Exceptions](exceptions.md), {insn}`LFSR`, {insn}`SFSR`, [Registers of the CPU](../architecture/registers.md)
