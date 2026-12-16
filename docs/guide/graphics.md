# Drawing in memory

The NS32CG16 and its relatives were made for laser printers, faxes and displays. They add eleven instructions that work on pictures held in memory, one bit for each dot.

| | |
|---|---|
| Combining rectangles | {insn}`BBOR` {insn}`BBAND` {insn}`BBXOR` {insn}`BBSTOD` {insn}`BBFOR` {insn}`BITWT` {insn}`EXTBLT` |
| Filling | {insn}`MOVMPi` |
| Horizontal runs | {insn}`SBITS` {insn}`TBITS` |
| Lines | {insn}`SBITPS` |

On other processors they cause {trap}`UND`. We have no such chip to test, so all of this comes from National {evidence}`documented`.

## A picture in memory

A picture is an array of *scan lines*, one after another. The *warp* is the distance in bytes from the start of a line to the start of the next. It can be more than the width of the picture.

Bit 0 of the first byte is the dot furthest left. So a dot is found just as {insn}`SBITi` finds a bit: dot *x* of line *y* is bit *x* + 8 × *warp* × *y* from the base.

This matters when a word or double word is drawn. Its low bits are on the left, so shifting it **left** moves the picture to the **right**.

## Moving a rectangle

To *BITBLT* is to combine a rectangle of one picture, the *source*, with part of another, the *destination*. (The name is from "bit block transfer".) Drawing a letter is the usual example. The source is the shape
of the letter, and the destination is the page.

The rectangles are handled a word at a time. That leaves two problems:

- **The dots may not line up.** A letter may have to start at dot 5 of a word. So each word of the source is shifted, and can affect two words of the destination.
- **The width may not be a whole number of words.** *Masks* remove the unwanted dots from the first and last word of each line.

### The registers

{insn}`BBOR`, {insn}`BBAND`, {insn}`BBXOR`, {insn}`BBSTOD` and {insn}`BBFOR` all use the same {src}`CG16PRS 2-12`:

| Place | Contents |
|---|---|
| R0 | Address of the source |
| R1 | Address of the destination |
| R2 | Dots to shift by, 0 to 15 |
| R3 | Height, in lines |
| R4 | Mask for the first word of each line. The top half must be zero |
| R5 | Mask for the last word of each line. The top half must be zero |
| R6 | Source warp, adjusted |
| R7 | Destination warp, adjusted |
| `0(SP)` | Width in words, as a word |

The warps are *adjusted* because the addresses have already moved along the line when it ends. For a line of *w* words, use *warp* − 2 × (*w* − 1).

The instruction changes R0, R1 and R3. R3 ends as zero.

### Setting up

This draws a rectangle of 3 words by 20 lines with `BBOR`. The source's lines are 6 bytes apart, and the page's are 128:

```
        MOVQW   3, TOS          ; width
        ADDR    letter, R0
        ADDR    page, R1
        MOVQD   5, R2           ; start at dot 5
        ADDR    @20, R3
        MOVZWD  H'FFFF, R4      ; keep all of the first word
        MOVZWD  H'00FF, R5      ; and the left half of the last
        MOVQD   2, R6           ; 6 - 2 * (3 - 1)
        ADDR    @124, R7        ; 128 - 2 * (3 - 1)
        CMPB    R2, 0
        BBOR
        ADJSPB  -2              ; remove the width
        BR      done
letter: .blkb   120
page:   .blkb   2560
done:
```

**The comparison just before is needed.** It sets {flag}`L` unless the shift is zero, and the instruction relies on that to avoid work {src}`CG16PRS 2-21`.

### Overlapping rectangles

To scroll, the source and destination are parts of the same picture. As with {insn}`MOVSi`, the order then matters:

| To go | Do this |
|---|---|
| Down the lines | The normal way |
| Up the lines | Start at the last line, with both warps negative |
| From right to left | Use the option `DA`. Start at the last word of the line, swap the masks, and use *warp* + 2 × (*w* − 1) |

### Choosing the operation

| | Result where the source is 1 | Where it is 0 |
|---|---|---|
| {insn}`BBOR` | 1 | Unchanged |
| {insn}`BBAND` | Unchanged | 0 |
| {insn}`BBXOR` | Inverted | Unchanged |
| {insn}`BBSTOD` | 1 | 0 |

The option `-S` inverts the source first. `BBAND -S` erases the shape that `BBOR` draws.

{insn}`BBFOR` is a faster `BBOR` without options. {insn}`BITWT` does a single word, for source data that needs no masks. {insn}`EXTBLT` has another chip do the work.

## Compressed pictures

Most of a page is white. It takes less space to record the lengths of the runs: 300 white, 12 black, 80 white. Faxes do this.

{insn}`TBITS` measures a run, for compressing. {insn}`SBITS` draws one, for expanding.

## See also

[Bits and bit fields](bits.md), [Strings and blocks](strings.md), {insn}`SBITi`, {insn}`EXTi`
