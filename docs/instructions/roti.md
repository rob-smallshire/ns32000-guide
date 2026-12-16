# ROT*i*: Rotate

```{instruction} ROTi
```

## Description

`ROTi` rotates the bits of a byte, word or double word: left if the count is positive, right if it is negative. Each bit that leaves one end
comes back at the other {src}`ISR 5-134`.

The count is always a **signed byte**, whatever the length of the destination. From a register, only the low byte counts.
Keep it shorter than the destination: -7 to 7 for a byte, -15 to 15 for a word and -31 to 31 for a double word. Beyond that, National
doesn't define the result {src}`ISR 3-16`.

No flags change. In particular {flag}`C` doesn't take part.

## Examples

```{example} ROTB 3, R0
:values: |
:  R0 | H'AAAAAA81 | H'AAAAAA0C
`10000001` becomes `00001100`.
```

```{example} ROTW 8, R0
:values: |
:  R0 | H'AAAA1234 | H'AAAA3412
Swap the two bytes of a word.
```

To reverse all four bytes of a double word, for data from a machine that stores the most significant byte first:

```
        ROTW    8, R0           ; swap the low two bytes
        ROTD    16, R0          ; exchange the halves
        ROTW    8, R0           ; swap the other two
```

## Timing

National gives every shift the same range, without saying what chooses the figure. It's the count:

```{timings}
2 rotd | ROTD R1, R0 | Registers, counts from -32 to 31
```

The [plot for ASHi](ashi.md#timing) applies here too.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| Count | Clocks |
|---|---|
| 0 | 14 |
| *n*, or -*n* | 19 + *n* |

Add 1 if the count is in memory. We haven't timed a destination in memory. `ASHi`, `LSHi` and `ROTi` all take
the same time. So does `ASHB`, though we haven't timed a word. Between
registers, this model gives about 2 clocks too many.

## Uses and pitfalls

- **Rotate the short way round.** A left rotation by 31 is the same as a right rotation by 1, but takes 30 clocks longer
  {evidence}`measured`. For a double word, use counts from -16 to 16.
- **There is no rotation through C,** as some other processors have. For long shifts, combine `LSHi` and `ORi`.

## See also

{insn}`LSHi`, {insn}`ASHi`, {insn}`EXTi`
