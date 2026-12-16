# RETI: Return from interrupt

```{instruction} RETI
```

## Description

`RETI` returns from a vectored interrupt. It tells the NS32202 interrupt controller that this interrupt has been dealt with, and then restores PC, MOD, the PSR and SB, as `RETT`
does {src}`ISR 5-130`.

The controller won't pass on interrupts of the same or a lower priority until it hears this. The message is a read from address H'FFFE00, and if the interrupt came
through a second controller, another read from that.

## Examples

```{example} RETI
```

## Timing

```{timings}
- | RETI | One controller, to an instruction of one word | 82
```

## Uses and pitfalls

- **Use it only for vectored interrupts.** After NMI, a trap, or an interrupt that wasn't vectored, it would mislead the controller. Use `RETT`
  {src}`ISR 5-130`.
- **It has no constant.** An interrupt comes at any moment, so there are no arguments to discard.

## See also

{insn}`RETT`, {insn}`WAIT`, {insn}`SETCFG`, [Interrupts](../architecture/traps.md#interrupts)
