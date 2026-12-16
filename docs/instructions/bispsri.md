# BISPSR*i*: Bit set in PSR

```{instruction} BISPSRi
```

## Description

`BISPSRi` sets chosen flags in the [PSR](../architecture/processor-status-register.md), and leaves the rest alone. Each bit that is 1 in the source sets the flag in the same
place {src}`ISR 5-31`. The masks are in a table at {insn}`BICPSRi`.

`BISPSRB` can reach only the user flags, and any program may use it. `BISPSRW` can reach all of them, and needs supervisor mode.

## Examples

```{example} BISPSRB 1
:values: |
:  C | any | 1
Set C, to add or subtract one more.
```

```{example} BISPSRW H'800
Allow maskable interrupts.
```

```{example} BISPSRW H'200
Use the user stack. In a trap handler, this is how to reach the caller's stack.
```

## Timing

```{timings}
- | BISPSRB 1 | Immediate | 32
- | BISPSRW H'800 | Immediate | 44
```

### Cost model

We haven't timed it, but National's figures are the same as for {insn}`BICPSRi`, so use that page's {evidence}`inferred`.

## Uses and pitfalls

- **Setting {flag}`T` starts tracing,** and any program can do it. The next instruction is followed by a trap.
- **A supervisor program can enter user mode** with `BISPSRW H'300`, which sets {flag}`U` and {flag}`S` together. `RETT` is the usual way, because
  it also goes somewhere.
- **In user mode, `BISPSRW` traps** even if it would change nothing.

## See also

{insn}`BICPSRi`, {insn}`LPRi`, {insn}`RETT`, [Traps and interrupts](../architecture/traps.md)
