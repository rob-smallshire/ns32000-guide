# SFSR: Store floating-point status register

```{instruction} SFSR
```

## Description

`SFSR` copies the [floating-point status register](../floating-point/registers.md#the-status-register) to a general register or memory, as a double word
{src}`ISR 5-148`. The FSR doesn't change, not even its TT field.

## Examples

```{example} SFSR TOS
Save the FSR on the stack.
```

Find out whether any result so far was rounded:

```
        SFSR    R0
        TBITB   6, R0           ; IF
        BFS     rounded
```

## Timing

```{timings}
3 sfsr | SFSR R0 | Register | 17
7 float-sfsr-m | SFSR 4(R3) | Memory | 24
```

### Cost model

To a register it takes 33 clocks {evidence}`modelled`. To memory, add [the cost of the operand](../timing/cost-model.md#operands), and 1 more.

## Uses and pitfalls

- **In a trap handler, use it to learn what went wrong.** TT, the lowest three bits, has the reason.
- **Read it before the next floating-point instruction,** which will replace TT. IF and UF last longer.
- **Ignore bits 16 to 31.** They read as zero on the NS32081, and mean something on later FPUs.

## See also

{insn}`LFSR`, {insn}`SPRi`, [Registers and status](../floating-point/registers.md), [Exceptions](../floating-point/exceptions.md)
