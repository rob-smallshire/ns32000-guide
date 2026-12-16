# CXPD: Call external procedure with descriptor

```{instruction} CXPD
```

## Description

`CXPD` calls a procedure in any [module](../architecture/modules.md), as `CXP` does, but takes the descriptor from its operand instead of the link
table {src}`ISR 5-53`. It is the way to call a procedure that was passed as an argument, or that is chosen while the program runs.

The operand is the address of a descriptor: the new MOD in the low half, and the distance from the module's program base in the high half.

```{bit-fields} Procedure descriptor
offset | 16 | operand1
module | 16 | operand0
```

## Examples

```{example} CXPD 8(SB)
Call the procedure whose descriptor is stored in this module's static variables.
```

To pass a procedure as an argument, push its descriptor. `ADDR` of a link table entry does that
{src}`ISR 5-22`:

```
        ADDR    EXT(3), TOS     ; the descriptor, not an address
        CXP     EXT(1)
```

In the procedure that receives it, the descriptor is the last argument pushed, so after `ENTER` this calls it:

```
        CXPD    12(FP)
```

## Timing

```{timings}
- | CXPD 8(SB) | One module to another, even addresses | 58
```

### Cost model

We haven't timed it. It should take a little less than {insn}`CXP`, since it doesn't look up the link table {evidence}`inferred`.

## Uses and pitfalls

- **A descriptor isn't an address.** Don't use `JSR` or `JUMP` on it.
- **A descriptor in a register won't do.** `CXPD R3` takes R3 as the descriptor's address, not the descriptor.
- **Return with `RXP`.**

## See also

{insn}`CXP`, {insn}`RXP`, {insn}`ADDR`, {insn}`JSR`, [Modules](../architecture/modules.md)
