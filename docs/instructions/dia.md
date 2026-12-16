# DIA: Diagnose

```{instruction} DIA
```

## Description

`DIA` branches to itself for ever, or until an interrupt. National meant it for breakpoint hardware and not for programs {src}`ISR 5-56`.

An external circuit can recognise an address and put `DIA` on the bus in place of the real instruction. The processor then goes round in circles harmlessly until
the circuit interrupts it. The return address is that of the `DIA`, so on return the real instruction can run.

## Examples

```{example} DIA
```

## Timing

```{timings}
- | DIA | Each time round | 13
```

## Uses and pitfalls

- **To stop and wait, use `WAIT`.** It leaves the bus free, and continues afterwards. `DIA` starts again after each interrupt.
- **In a dump, a run of `C2` bytes** is unlikely to be code.

## See also

{insn}`WAIT`, {insn}`BPT`, {insn}`NOP`
