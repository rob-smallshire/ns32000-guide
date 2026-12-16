# RET: Return from subroutine

```{instruction} RET
```

## Description

`RET` returns from a procedure that was called with `BSR` or `JSR`. It pops the return address, then adds *constant* to the stack
pointer {src}`ISR 5-128`.

The constant discards the arguments that the caller pushed, so that the caller needn't. Use `RET 0` if there are none.

## Examples

```{example} RET 16
:values: |
:  PC | H'00009000 | H'00009010
:  SP | H'0000F000 | H'0000F014
:  double word at H'F000 | H'00009010 | H'00009010
Return, and discard four double words of arguments. SP rises by 20 altogether.
```

## Timing

```{timings}
3 bsr | BSR t_ret | Together with the `RET 0` it calls | 42
```

### Cost model

Use 15 clocks for the execution, with an even stack, and add the [refill](../timing/cost-model.md#branches) for the instruction that it returns
to {evidence}`modelled`. The constant doesn't matter.

## Uses and pitfalls

- **Match the call.** `RXP` returns from `CXP` and `CXPD`, `RETT` from a trap and `RETI` from a vectored interrupt. Each finds something
  different on the stack.
- **The constant counts bytes,** not arguments. Keep it a multiple of 4 and the stack stays aligned.
- **It is a signed number,** as any displacement is. A negative one would leave the stack pointer below what was popped, where an interrupt
  could overwrite it.
- **With a variable number of arguments,** return with `RET 0`, and let the caller remove them with `ADJSPi`.

## See also

{insn}`BSR`, {insn}`JSR`, {insn}`RXP`, {insn}`ADJSPi`, [Procedures and stack frames](../guide/procedures.md)
