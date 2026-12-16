# BBOR: Bit-aligned block transfer, OR

```{instruction} BBOR
```

## Description

`BBOR` draws one rectangle of dots over another. Where the source has a 1, the destination becomes 1 {src}`CG16PRS 2-11`. It is one of the NS32CG16's graphics instructions.

The registers are those of every block transfer. [Drawing in memory](../guide/graphics.md#the-registers) explains them:

| Place | Contents |
|---|---|
| R0, R1 | Addresses of the source and the destination |
| R2 | Dots to shift by, 0 to 15 |
| R3 | Height, in lines |
| R4, R5 | Masks for the first and last words of each line |
| R6, R7 | Adjusted warps of the source and the destination |
| `0(SP)` | Width in words, as a word |

| Option | Meaning |
|---|---|
| `DA` | Work from right to left, lowering the addresses. `IA`, from left to right, is the default |
| `-S` | Invert the source. `S` is the default |

Each word of the source is masked and shifted, and then combined with a double word of the destination.

## Examples

```{example} BBOR
Draw a shape.
```

```{example} BBOR -S
Draw everything but the shape.
```

With *width* 2, *height* 2, a shift of 2, masks H'F800 and H'00FF, and adjusted warps of 1 and H'13E {src}`CG16PRS 2-20`:

| Memory | Source | Destination before | Destination after |
|---|---|---|---|
| First line | `12 34 56` | `00 00 00 00` | `00 C0 58 01` |
| Second line | `78 9A BC` | `00 00 00 00` | `00 60 F2 02` |

## Timing

National gives this time for a shift of up to 8, and memory without wait states {src}`32CG16DS pdf 79`:

> 42 + (107 + 44 × (*width* − 2)) × *height* clocks

For a longer shift, add (*shift* − 8) × *width* × *height*. So a rectangle of 3 words by 20 lines takes 42 + (107 + 44) × 20 = 3,062.

We have no chip to time.

## Uses and pitfalls

- **Draw text** on a page that may already have something on it.
- **Compare first.** Put `CMPB R2, 0` immediately before it, to set {flag}`L` for a shift that isn't zero {src}`CG16PRS 2-21`.
- **An interrupt can come in the middle.** The instruction keeps its state in the registers, in the J and K bits of the PSR, and on the stack. An interrupt routine that uses these instructions itself must first clear those bits, with `BICPSRB H'18`.
- **A rectangle one word wide** uses the first mask only.

## See also

{insn}`BBAND`, {insn}`BBXOR`, {insn}`BBSTOD`, {insn}`BBFOR`, {insn}`BITWT`, {insn}`EXTBLT`, [Drawing in memory](../guide/graphics.md)
