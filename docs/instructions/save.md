# SAVE: Save registers

```{instruction} SAVE
```

## Description

`SAVE` pushes any of the registers R0 to R7, as double words, starting with the lowest number {src}`ISR 5-142`.

## Examples

```{example} SAVE [R0, R2, R7]
:values: |
:  R0 | H'00000010 | H'00000010
:  R2 | H'FFFFFFEF | H'FFFFFFEF
:  R7 | H'FFFFF9AB | H'FFFFF9AB
:  SP | H'0000FFEC | H'0000FFE0
:  double word at H'FFE8 | any | H'00000010
:  double word at H'FFE4 | any | H'FFFFFFEF
:  double word at H'FFE0 | any | H'FFFFF9AB
Two bytes, however many registers are named.
```

## Timing

```{timings}
7 frames-save-0 | SAVE [] | No registers | –
7 frames-save-1 | SAVE [R0] | One | –
7 frames-save-2 | SAVE [R0, R1] | Two | –
7 frames-save-3 | SAVE [R0, R1, R2, R3] | Four | –
3 save-1 | SAVE [R0]; RESTORE [R0] | One, and back again | 48
3 save-7 | SAVE [R0, R1, R2, R3, R4, R5, R6]; RESTORE [R0, R1, R2, R3, R4, R5, R6] | Seven, and back again | 186
```

**The first register costs about 6 clocks more than each one after it.**

**For one or two registers, moves are quicker.** Pushing one with `MOVD` takes 20 clocks and popping it 17. `SAVE` and `RESTORE` together take about 35 clocks, and then 24 for each register, so they win from
three registers up {evidence}`measured`. They are always shorter.

**On an NS32016 Rev. R** it is up to 1.6 clocks quicker {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

The execution takes 13 clocks with an empty list, and 21 + 10*n* with *n* registers {evidence}`modelled`. The bus always has less to do. This takes the stack to be even.

## Uses and pitfalls

- **Use the same list for `RESTORE`.**
- **At the start of a procedure with a frame, use `ENTER`.** It saves registers too, and costs less than both.
- **In an interrupt or trap handler,** save every register that the handler changes. The processor saves only PC, MOD and PSR.
- **Floating-point registers** need separate `MOVf` instructions.

## See also

{insn}`RESTORE`, {insn}`ENTER`, {insn}`MOVi`, [Top of stack](../addressing-modes/top-of-stack.md), [Recognising compiled code](../software/compiled-code.md)
