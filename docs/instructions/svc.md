# SVC: Supervisor call

```{instruction} SVC
```

## Description

`SVC` calls the operating system. It causes a trap, which changes to supervisor mode and goes to the handler for vector 5
{src}`ISR 5-163`. See [traps and interrupts](../architecture/traps.md) for how.

The instruction has no operand. How the caller says what it wants is up to the operating system. A number in a register is one way. Acorn's
Pandora expects a byte straight after the instruction.

## Examples

```{example} SVC
```

## Timing

```{timings}
7 traps-svc | SVC | With a short handler, and its return | –
```

This is the time from the instruction to the one after it, with a handler of `ADDQD 1, 0(SP)`, which takes 28 clocks, and `RETT 0`. [How long a trap takes](../architecture/traps.md#how-long-a-trap-takes) compares them all. National gives 73 clocks to reach the handler's first instruction, and 65 for {insn}`RETT`.

Pandora's simplest call takes about 525 clocks, including its own work {evidence}`measured`.

## Uses and pitfalls

- **The return address is that of the `SVC` itself,** not the instruction after it. The handler must add 1, or more if data follows
  {src}`ISR 5-163`.
- **The handler runs on the interrupt stack.** Arguments that the caller pushed are on the other one. `RETT` can discard them, with its constant.
- **In old code, data may follow.** A disassembler has to know the system's conventions, or it will take the byte after `E2` for an instruction.

## See also

{insn}`RETT`, {insn}`BPT`, {insn}`FLAG`, [Traps and interrupts](../architecture/traps.md), [Pandora and Panos](../systems/pandora.md)
