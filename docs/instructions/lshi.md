# LSH*i*: Logical shift

```{instruction} LSHi
```

## Description

`LSHi` shifts an unsigned number, or a pattern of bits: left if the count is positive, right if it is negative. Zeros fill the space at either
end {src}`ISR 5-88`.

The count is always a **signed byte**, whatever the length of the destination. From a register, only the low byte counts.
Keep it shorter than the destination: -7 to 7 for a byte, -15 to 15 for a word and -31 to 31 for a double word. Beyond that, National
doesn't define the result {src}`ISR 3-16`.

No flags change. The bits shifted out are lost, and don't go to {flag}`C` as on many other processors.

## Examples

```{example} LSHD -4, R0
:values: |
:  R0 | H'F0000010 | H'0F000001
Divide an unsigned number by 16.
```

```{example} LSHB 4, R0
:values: |
:  R0 | H'AAAAAA5C | H'AAAAAAC0
The low digit moves up, and the high one is lost. The rest of R0 is untouched.
```

## Timing

National gives every shift the same range, without saying what chooses the figure. It's the count:

```{timings}
2 lshd | LSHD R1, R0 | Registers, counts from -32 to 31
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

- **To take out a field of bits,** use `EXTi`, which shifts and masks in one instruction.
- **For signed numbers,** shift right with `ASHi`, which keeps the sign.
- **To save the last bit shifted out,** copy it with `TBITi` before you shift.

## See also

{insn}`ASHi`, {insn}`ROTi`, {insn}`EXTi`, {insn}`DEIi`
