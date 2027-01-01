# SKPS*i*: Skip string

```{instruction} SKPSi
```

## Description

`SKPSi` searches a string. It moves along the string without copying or comparing, until an option stops it {src}`ISR 5-149`.

| Register | Before | After |
|---|---|---|
| R0 | How many elements to look at, at most | How many are left, counting the one that stopped it |
| R1 | The string | The element that stopped it |
| R4 | The value to match | The same |

With `U` it stops at the first element equal to R4: it finds something. With `W` it stops at the first that isn't: it skips something. `B` searches backwards.
{flag}`F` says whether it stopped for that reason. R2 isn't used.

## Examples

```{example} SKPSB U
Find the first byte equal to R4.
```

```{example} SKPSB B, W
Skip backwards over bytes equal to R4, such as the spaces at the end of a line.
```

The length of a string that ends in a zero byte, as C's `strlen` gives:

```
        MOVD    R1, R2          ; remember the start
        MOVQD   -1, R0
        LSHD    -1, R0          ; the longest count
        MOVQD   0, R4
        SKPSB   U
        MOVD    R1, R0
        SUBD    R2, R0          ; R0 = the length
```

## Timing

To look at *n* elements at even addresses, not counting the setting up of registers {evidence}`measured`:

| | Clocks | National |
|---|---|---|
| `SKPSB` or `SKPSW` | 56 + 31*n* | 51 + 30*n* |
| `SKPSD` | 56 + 35*n* | 51 + 34*n* |
| *n* = 0 | 11 to 14 | 51 |

National's are from {src}`ISR B-10`. `U` and `W` add only a clock or two to the whole.

**On an NS32016 Rev. R** each element takes longer {evidence}`measured`: 3 to 3.5 clocks for bytes and words, and about 2 for double words. See [Chip revisions](../timing/revisions.md).

### Cost model

Use the measured figures as the whole time. For *n* = 0 use 14 clocks.

## Uses and pitfalls

- **Test F afterwards.** `BFS` means that it was found. Otherwise R1 points just past the end.
- **Without `U` or `W` it only counts,** and gives nothing that an addition couldn't.
- **To find any of several characters,** use {insn}`SKPST`.
- **`SKPSD U` finds a double word** in a table, at 4-byte steps.

## See also

{insn}`SKPST`, {insn}`CMPSi`, {insn}`MOVSi`, {insn}`FFSi`, [Strings and blocks](../guide/strings.md)
