# WAIT: Wait for interrupt

```{instruction} WAIT
```

## Description

`WAIT` stops the processor until an interrupt arrives. After the handler returns, the next instruction runs {src}`ISR 5-168`.

While it waits, the processor leaves the bus free, for other devices to use.

## Examples

```{example} WAIT
```

An idle loop, for when an operating system has nothing to do:

```
idle:   WAIT
        BR      idle
```

## Timing

```{timings}
- | WAIT | Before it starts waiting | 6 or 7
```

## Uses and pitfalls

- **If {flag}`I` is clear, only NMI can end it.** So it may stop the machine for good, and any program can do that.
- **The handler is called before the program goes on.** `WAIT` doesn't just continue, as on some processors.

## See also

{insn}`DIA`, {insn}`RETI`, {insn}`BISPSRi`, [Interrupts](../architecture/traps.md#interrupts)
