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
3 enter-0 | ENTER [], 0; EXIT [] | No registers | 49
3 enter-1 | ENTER [R0], 0; EXIT [R0] | One | 72
3 enter-2 | ENTER [R0, R1], 0; EXIT [R0, R1] | Two | 95
3 enter-7 | ENTER [R0, R1, R2, R3, R4, R5, R6], 0; EXIT [R0, R1, R2, R3, R4, R5, R6] | Seven | 210
3 enter-local | ENTER [], 16; EXIT [] | With local variables | 49
```

**The first register costs about 16 clocks more than each one after it.** National's table doesn't mention this
{src}`ISR B-7`. The size of the local variables makes no difference.

### Cost model

The execution takes 28 clocks with an empty list, and 38 + 8*n* with *n* registers {evidence}`modelled`. The bus always has less to do. These take the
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
