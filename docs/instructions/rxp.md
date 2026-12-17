# RXP: Return from external procedure

```{instruction} RXP
```

## Description

`RXP` returns from a procedure that was called with `CXP` or `CXPD`. It pops the return address and the caller's MOD, and reloads SB from the
caller's module descriptor. Then it adds *constant* to the stack pointer, to discard the arguments {src}`ISR 5-138`.

## Examples

```{example} RXP 16
:values: |
:  PC | H'0000F033 | H'00009005
:  MOD | H'0020 | H'0010
:  SB | H'0000F100 | H'00009080
:  SP | H'00001018 | H'00001030
:  double word at H'1018 | H'00009005 | H'00009005
:  double word at H'101C | H'00000010 | H'00000010
:  double word at H'10 | H'00009080 | H'00009080
Return, and discard four double words of arguments. SP rises by 24 altogether.
```

## Timing

```{timings}
3 cxp | CXP EXT(2) | Together with the `RXP 0` it calls, in one module | 92
```

### Cost model

Use 23 clocks for the execution, and add the [refill](../timing/cost-model.md#branches) {evidence}`modelled`. It reads 5
{term}`bus cycles <bus cycle>` of data. This takes the stack and the module's descriptor to be even.

## Uses and pitfalls

- **SB comes from the descriptor, not the stack.** If a procedure changes SB with `LPRi`, its callers in the same module won't see the old
  value again until something reloads it.
- **Never mix it with `BSR`.** `RXP` would take whatever lies above the return address as the new MOD.

## See also

{insn}`CXP`, {insn}`CXPD`, {insn}`RET`, {insn}`RETT`, [Procedures and stack frames](../guide/procedures.md)
