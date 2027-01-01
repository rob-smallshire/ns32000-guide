# ENTER: Enter a procedure

```{instruction} ENTER
```

## Description

`ENTER` begins a procedure. It makes the stack frame and saves registers, in one instruction {src}`ISR 5-60`:

1. Pushes FP.
2. Copies SP to FP.
3. Lowers SP by *constant* bytes, to make room for local variables.
4. Pushes each register in the list, starting with the lowest number.

The arguments are then at fixed distances above FP, and the local variables below it. See
[procedures and stack frames](../guide/procedures.md) for a picture.

Write the list in brackets. An empty one is `[]`.

## Examples

```{example} ENTER [R0, R2, R7], 16
:values: |
:  R0 | H'00000010 | H'00000010
:  R2 | H'FFFFFFEF | H'FFFFFFEF
:  R7 | H'FFFFF9AB | H'FFFFF9AB
:  FP | H'000010F8 | H'000010EC
:  SP | H'000010F0 | H'000010D0
:  double word at H'10EC | any | H'000010F8
:  double word at H'10D8 | any | H'00000010
:  double word at H'10D4 | any | H'FFFFFFEF
:  double word at H'10D0 | any | H'FFFFF9AB
Between the old FP and the saved R0 lie 16 bytes for local variables. They hold whatever was there before.
```

## Timing

```{timings}
7 frames-enter-0 | ENTER [], 8 | No registers | –
7 frames-enter-1 | ENTER [R0], 8 | One | –
7 frames-enter-2 | ENTER [R0, R1], 8 | Two | –
7 frames-enter-3 | ENTER [R0, R1, R2, R3], 8 | Four | –
3 enter-2 | ENTER [R0, R1], 0; EXIT [R0, R1] | Two, with its `EXIT` | 95
```

**The first register costs about 5 clocks more than each one after it.** National's table doesn't mention this
{src}`ISR B-7`. The size of the local variables makes no difference {evidence}`measured`.

**On an NS32016 Rev. R** it is up to 1.5 clocks quicker {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

The execution takes 23 clocks with an empty list, and 30 + 10*n* with *n* registers {evidence}`modelled`. The bus always has less to do. These take the
stack to be even.

## Uses and pitfalls

- **Use the same list for `EXIT`.** It restores whatever it is told to, and nothing checks that the lists match.
- **The local variables start with rubbish.** Clear any that need it.
- **Keep the constant a multiple of 4,** so that the stack stays aligned.
- **A short procedure may not need it.** With few arguments and no local variables, reaching them with `8(SP)` saves about 48 clocks.
  But `SP` then moves with every push.
- **In old code, `82` hex often marks the start of a procedure,** and the byte after it says which registers the procedure uses.

## See also

{insn}`EXIT`, {insn}`SAVE`, {insn}`BSR`, {insn}`CXP`, [Procedures and stack frames](../guide/procedures.md), [Recognising compiled code](../software/compiled-code.md)
