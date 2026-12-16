# MOVMP*i*: Move multiple pattern

```{instruction} MOVMPi
```

## Description

`MOVMPi` stores the same value again and again {src}`CG16PRS 2-31`.

| Register | Before | After |
|---|---|---|
| R0 | Address to store at | The address after the last, by the same step |
| R1 | Step between addresses, in bytes, signed | Unchanged |
| R2 | How many times, unsigned | 0 |
| R3 | The value | Unchanged |

If R2 is zero, it stores nothing.

## Examples

```{example} MOVMPD
Store the double word in R3, R2 times.
```

To clear 32 KB:

```
        ADDR    page, R0
        MOVQD   4, R1
        ADDR    @8192, R2
        MOVQD   0, R3
        MOVMPD
        BR      done
page:   .blkb   32768
done:
```

## Timing

For R2 = *n*, and memory without wait states {src}`32CG16DS pdf 80`:

| | National |
|---|---|
| `MOVMPB`, `MOVMPW` | 16 + 7*n* |
| `MOVMPD` | 16 + 8*n* |

We have no chip to time.

## Uses and pitfalls

- **Use double words to fill.** They take an eighth more time than words, for twice as much memory.
- **Draw a vertical bar,** with the warp of the picture as the step.
- **The NS32016 doesn't have it.** There, [overlapping strings](movsi.md) can do the same with {insn}`MOVSi`.

## See also

{insn}`MOVSi`, {insn}`MOVMi`, {insn}`SBITS`, {insn}`BBSTOD`, [Drawing in memory](../guide/graphics.md)
