# RESTORE: Restore registers

```{instruction} RESTORE
```

## Description

`RESTORE` pops any of the registers R0 to R7, starting with the highest number. It is the opposite of `SAVE` {src}`ISR 5-126`.

## Examples

```{example} RESTORE [R0, R2, R7]
:values: |
:  R0 | H'BBBBBBBB | H'00000010
:  R2 | H'BBBBBBBB | H'FFFFFFEF
:  R7 | H'BBBBBBBB | H'FFFFF9AB
:  SP | H'0000FFE0 | H'0000FFEC
:  double word at H'FFE0 | H'FFFFF9AB | H'FFFFF9AB
:  double word at H'FFE4 | H'FFFFFFEF | H'FFFFFFEF
:  double word at H'FFE8 | H'00000010 | H'00000010
```

## Timing

```{timings}
7 frames-restore-0 | RESTORE [] | No registers | –
7 frames-restore-1 | RESTORE [R0] | One | –
7 frames-restore-2 | RESTORE [R0, R1] | Two | –
7 frames-restore-3 | RESTORE [R0, R1, R2, R3] | Four | –
3 save-7 | SAVE [R0, R1, R2, R3, R4, R5, R6]; RESTORE [R0, R1, R2, R3, R4, R5, R6] | Seven, saved and restored | 186
```

**On an NS32016 Rev. R** it is up to 1.2 clocks quicker {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

The execution takes 11 clocks with an empty list, and 19 + 13*n* with *n* registers {evidence}`modelled`. The bus has less to do. This takes the stack to be even. See {insn}`SAVE` for when
separate moves are quicker.

## Uses and pitfalls

- **The order in the list doesn't matter.** `RESTORE [R7, R0]` is the same instruction as `RESTORE [R0, R7]`, and both undo `SAVE [R0, R7]`.
- **The list is stored backwards.** Bit 0 stands for R7 here, but for R0 in `SAVE`.
- **The stack must be as `SAVE` left it.**

## See also

{insn}`SAVE`, {insn}`EXIT`, {insn}`MOVi`
