# BBFOR: Bit-aligned block transfer, fast OR

```{instruction} BBFOR
```

## Description

`BBFOR` does the same as {insn}`BBOR`, faster, but has no options {src}`CG16PRS 2-11`. It is one of the NS32CG16's graphics instructions.

The registers are those of every block transfer. [Drawing in memory](../guide/graphics.md#the-registers) explains them:

| Place | Contents |
|---|---|
| R0, R1 | Addresses of the source and the destination |
| R2 | Dots to shift by, 0 to 15 |
| R3 | Height, in lines |
| R4, R5 | Masks for the first and last words of each line |
| R6, R7 | Adjusted warps of the source and the destination |
| `0(SP)` | Width in words, as a word |

Each word of the source is masked and shifted, and then combined with a double word of the destination. It can only work from left to right.

## Examples

```{example} BBFOR
Draw a shape, from left to right.
```


## Timing

National gives this time for a shift of up to 8, and memory without wait states {src}`32CG16DS pdf 79`:

> 48 + (74 + 32 × (*width* − 2)) × *height* clocks

For a longer shift, add (*shift* − 8) × *width* × *height*. If the shift is zero, it is 48 + (61 + 25 × (*width* − 2)) × *height*.

We have no chip to time.

## Uses and pitfalls

- **Use it for text** instead of `BBOR`. It saves about a quarter of the time.
- **Compare first.** Put `CMPB R2, 0` immediately before it, to set {flag}`L` for a shift that isn't zero {src}`CG16PRS 2-21`.
- **An interrupt can come in the middle.** The instruction keeps its state in the registers, in the J and K bits of the PSR, and on the stack. An interrupt routine that uses these instructions itself must first clear those bits, with `BICPSRB H'18`.
- **A rectangle one word wide** uses the first mask only.

## See also

{insn}`BBOR`, {insn}`BBAND`, {insn}`BBXOR`, {insn}`BBSTOD`, {insn}`BITWT`, {insn}`EXTBLT`, [Drawing in memory](../guide/graphics.md)
