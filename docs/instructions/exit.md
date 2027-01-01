# EXIT: Exit a procedure

```{instruction} EXIT
```

## Description

`EXIT` undoes what `ENTER` did {src}`ISR 5-62`:

1. Pops each register in the list, starting with the highest number.
2. Copies FP to SP, which discards the local variables.
3. Pops FP, which brings back the caller's frame.

`RET` or `RXP` follows, to return.

## Examples

```{example} EXIT [R0, R2, R7]
:values: |
:  R0 | H'CCCCCCCC | H'00000010
:  R2 | H'CCCCCCCC | H'FFFFFFEF
:  R7 | H'CCCCCCCC | H'FFFFF9AB
:  FP | H'000010EC | H'00001000
:  SP | H'000010D0 | H'000010F0
:  double word at H'10D0 | H'FFFFF9AB | H'FFFFF9AB
:  double word at H'10D4 | H'FFFFFFEF | H'FFFFFFEF
:  double word at H'10D8 | H'00000010 | H'00000010
:  double word at H'10EC | H'00001000 | H'00001000
Whatever lies between the registers and the old FP is discarded.
```

## Timing

```{timings}
7 frames-exit-0 | EXIT [] | No registers | –
7 frames-exit-1 | EXIT [R0] | One | –
7 frames-exit-2 | EXIT [R0, R1] | Two | –
7 frames-exit-3 | EXIT [R0, R1, R2, R3] | Four | –
3 enter-2 | ENTER [R0, R1], 0; EXIT [R0, R1] | Two, with its `ENTER` | 95
```

**On an NS32016 Rev. R** it is up to 2.6 clocks quicker {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

The execution takes 27 clocks with an empty list, and 35 + 13*n* with *n* registers {evidence}`modelled`. The bus always has less to do. These take the
stack to be even. It comes out about 3 clocks too high.

## Uses and pitfalls

- **SP must be where `ENTER` left it,** or the registers will be read from the wrong place. Remove anything that was pushed since. SP itself is then
  set from FP, so the return will still work, which can hide the mistake.
- **The list is stored backwards.** Bit 0 stands for R7 here, but for R0 in `ENTER` {src}`ISR 5-62`. The assembler sees to it, and a disassembler must too.
- **To return a result in a saved register,** leave that register out of both lists.

## See also

{insn}`ENTER`, {insn}`RESTORE`, {insn}`RET`, {insn}`RXP`, [Procedures and stack frames](../guide/procedures.md)
