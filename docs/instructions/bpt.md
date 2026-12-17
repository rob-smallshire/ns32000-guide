# BPT: Breakpoint trap

```{instruction} BPT
```

## Description

`BPT` causes a trap to the handler for vector 8, which is meant for a debugger {src}`ISR 5-32`.

It is one byte long, so it can replace the first byte of any instruction. The return address is that of the `BPT` itself. The debugger puts back the original
byte and returns, and the instruction runs.

## Examples

```{example} BPT
```

## Timing

```{timings}
7 traps-bpt | BPT | With a short handler, and its return | –
```

This is the time from the instruction to the one after it, with a handler of `ADDQD 1, 0(SP)`, which takes 28 clocks, and `RETT 0`. [How long a trap takes](../architecture/traps.md#how-long-a-trap-takes) compares them all. National gives 73 clocks to reach the handler's first instruction.

## Uses and pitfalls

- **To keep a breakpoint after passing it,** a debugger restores the byte, sets {flag}`T` in the saved PSR and returns. After one instruction, the
  trace trap gives it the chance to put `BPT` back.
- **It can't be placed in ROM.** The [MMU's breakpoint registers](../memory-management/index.md) can watch an address there instead.

## See also

{insn}`SVC`, {insn}`DIA`, {insn}`RETT`, [Tracing](../architecture/traps.md#tracing)
