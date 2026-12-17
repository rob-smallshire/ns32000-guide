# LFSR: Load floating-point status register

```{instruction} LFSR
```

## Description

`LFSR` copies a double word to the [floating-point status register](../floating-point/registers.md#the-status-register) {src}`ISR 5-83`. That sets the way of rounding, chooses
which exceptions trap, and clears or sets the flags.

## Examples

```{example} LFSR R0
Load all the fields from R0.
```

Round towards zero from now on, and leave the other fields alone:

```
        SFSR    R0
        ANDW    H'FE7F, R0      ; clear the mode, bits 7 and 8
        ORW     H'0080, R0      ; 01: towards zero
        LFSR    R0
```

## Timing

```{timings}
3 lfsr | LFSR R1 | Register | 24
7 float-lfsr-m | LFSR 4(R3) | Memory | 34
```

### Cost model

From a register it takes 34 clocks {evidence}`modelled`. From memory, add [the cost of the operand](../timing/cost-model.md#operands), less 2.

## Uses and pitfalls

- **Clear IF and UF yourself.** Arithmetic only ever sets them. They stay set until `LFSR` clears them.
- **Change only what you mean to.** Read the register with {insn}`SFSR`, change it, and load it back, as National advises {src}`ISR 2-12`.
- **It doesn't change TT to show an error of its own.** Loading can't fail.

## See also

{insn}`SFSR`, {insn}`SETCFG`, [Registers and status](../floating-point/registers.md), [Exceptions](../floating-point/exceptions.md)
