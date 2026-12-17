# BSR: Branch to subroutine

```{instruction} BSR
```

## Description

`BSR` calls a procedure at a fixed distance. It pushes the address of the next instruction, four bytes, and branches. `RET` comes
back {src}`ISR 5-34`.

## Examples

```{example} BSR *+16
:values: |
:  PC | H'00009000 | H'00009010
:  SP | H'0000FFD4 | H'0000FFD0
:  double word at H'FFD0 | any | H'00009002
The return address is that of the instruction after this one.
```

## Timing

```{timings}
3 bsr | BSR t_ret | Together with the `RET 0` it calls | 42
```

### Cost model

Use 17 clocks for the execution, and add the [refill](../timing/cost-model.md#branches) {evidence}`modelled`. It moves two
{term}`bus cycles <bus cycle>` of data, so its bus time is 12 clocks with a one-byte {term}`displacement`, or 18 with a four-byte one.
These take the stack to be even.

## Uses and pitfalls

- **It is the cheapest call.** `JSR` to a fixed address takes 4 to 5 clocks more, and `CXP` about twice as long.
- **Push the arguments first.** See [procedures](../guide/procedures.md) for how they are found again.
- **It stays in the same [module](../architecture/modules.md).** To call another module, use `CXP`.

## See also

{insn}`RET`, {insn}`JSR`, {insn}`CXP`, {insn}`ENTER`, [Procedures and stack frames](../guide/procedures.md)
