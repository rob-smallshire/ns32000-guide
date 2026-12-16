# SBITPS: Set bit perpendicular string

```{instruction} SBITPS
```

## Description

`SBITPS` sets single bits at equal distances {src}`CG16PRS 2-40`. It can draw lines in eight directions.

| Register | Before | After |
|---|---|---|
| R0 | Base address | Unchanged |
| R1 | Number of the first bit, signed | Moved on by R2 × R3 |
| R2 | How many to set | 0 |
| R3 | Distance between them, in bits, signed | Unchanged |

For a picture whose lines are *w* bits apart, the distance decides the direction:

| R3 | Direction |
|---|---|
| 1 or −1 | Right or left |
| *w* or −*w* | Down or up |
| *w* + 1 or *w* − 1 | Diagonally down, to the right or left |
| −*w* + 1 or −*w* − 1 | Diagonally up, to the right or left |

## Examples

```{example} SBITPS
Set R2 bits.
```

## Timing

National gives 8 + 34 × R2 {src}`32CG16DS pdf 80`. We have no chip to time.

## Uses and pitfalls

- **For a horizontal line,** {insn}`SBITS` does up to 25 dots in little more time than this takes for one.
- **For a line at any other angle,** draw it as several short ones.

National's own example sets R2 to 5, but shows six bits set. We take the description to be right.

## See also

{insn}`SBITS`, {insn}`SBITi`, {insn}`TBITS`, [Drawing in memory](../guide/graphics.md)
