# BBSTOD: Bit-aligned block transfer, source to destination

```{instruction} BBSTOD
```

## Description

`BBSTOD` replaces a rectangle of the destination with one of the source {src}`CG16PRS 2-11`. It is one of the NS32CG16's graphics instructions.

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

Each word of the source is masked and shifted. The same dots of the destination are cleared, and then the two are ORed. So dots outside the masks don't change.

## Examples

```{example} BBSTOD
Copy a rectangle.
```

```{example} BBSTOD DA
Copy it from right to left.
```

With *width* 4, *height* 1, a shift of 4, and masks H'FFFC and H'3FFF {src}`CG16PRS 2-16`:

| Memory | Source | Destination before | Destination after |
|---|---|---|---|
| First four bytes | `FF DD CC BB` | `27 54 32 57` | `E7 DF CD BC` |
| Next four | `AA 99 88 FF` | `3B 87 21 E5` | `AB 9A 89 F8` |
| Last two |  | `A9 C4` | `AB C4` |

## Timing

National gives this time for a shift of up to 8, and memory without wait states {src}`32CG16DS pdf 79`:

> 66 + (170 + 60 × (*width* − 2)) × *height* clocks

For a longer shift, add (*shift* − 8) × *width* × *height*. 

We have no chip to time.

## Uses and pitfalls

- **Scroll, or move a window.** Take care with [overlapping rectangles](../guide/graphics.md#overlapping-rectangles).
- **To copy whole words,** without a shift or masks, {insn}`MOVSi` is faster.
- **Compare first.** Put `CMPB R2, 0` immediately before it, to set {flag}`L` for a shift that isn't zero {src}`CG16PRS 2-21`.
- **An interrupt can come in the middle.** The instruction keeps its state in the registers, in the J and K bits of the PSR, and on the stack. An interrupt routine that uses these instructions itself must first clear those bits, with `BICPSRB H'18`.
- **On an NS32CG16 Rev. B** it goes wrong with a shift, more than two words in a line, and a clock above 7.5 MHz. Halve the clock around it, by adding `M` to your options for {insn}`SETCFG`, and then taking it away {src}`BUGS89 pdf 27`.
- **A rectangle one word wide** uses the first mask only.

## See also

{insn}`BBOR`, {insn}`BBAND`, {insn}`BBXOR`, {insn}`BBFOR`, {insn}`BITWT`, {insn}`EXTBLT`, [Drawing in memory](../guide/graphics.md)
