# CXP: Call external procedure

```{instruction} CXP
```

## Description

`CXP` calls a procedure in another [module](../architecture/modules.md). Its operand is the number of an entry in the current module's link
table. The entry says which module the procedure is in, and where {src}`ISR 5-50`.

It does this:

1. Pushes MOD, as four bytes of which the upper two mean nothing.
2. Pushes the address of the next instruction.
3. Loads MOD from the entry's low half. That is the new module.
4. Loads SB from the new module's descriptor.
5. Goes to the address given by the new module's program base plus the entry's high half.

`RXP` undoes it. The procedure runs with its own SB, and so finds its own static variables.

## Examples

```{example} CXP EXT(1)
:values: |
:  MOD | H'0010 | H'0020
:  SB | H'00009080 | H'0000F100
:  PC | H'00009005 | H'0000F010
:  SP | H'0000FFF8 | H'0000FFF0
:  double word at H'14 | H'000090A0 | H'000090A0
:  double word at H'90A4 | H'00100020 | H'00100020
:  double word at H'20 | H'0000F100 | H'0000F100
:  double word at H'28 | H'0000F000 | H'0000F000
:  double word at H'FFF0 | any | H'00009007
Entry 1 is at H'90A4. It names the module at H'20, and a procedure H'10 bytes into it. The four last rows but one are the tables that
lead there.
```

## Timing

```{timings}
3 cxp | CXP EXT(2) | Together with the `RXP 0` it calls, in one module | 92
7 calls-cxp | CXP EXT(0) | The same, into another module | 92
```

### Cost model

Use 53 clocks for the execution, and add the [refill](../timing/cost-model.md#branches) {evidence}`modelled`. It moves 11
{term}`bus cycles <bus cycle>` of data, so the bus has less to do than the rest. This takes every table and the stack to be even.

**A call and return cost about twice what `BSR` and `RET` do.** For a procedure in the same module, use those.

## Uses and pitfalls

- **In National's assembler,** you name the procedure, and the linker chooses the number. `CXP EXT(n)` gives the number itself.
- **A module's procedures must start within 64 KB** of its program base, because the entry has 16 bits for the distance.
- **The procedure must return with `RXP`.** So one called from inside its module as well as outside should be called with `CXP` every time.
- **To call through a pointer,** use `CXPD`.

## See also

{insn}`CXPD`, {insn}`RXP`, {insn}`BSR`, [Modules](../architecture/modules.md), [External mode](../addressing-modes/external.md), [Object formats](../software/object-formats.md), [Recognising compiled code](../software/compiled-code.md)
