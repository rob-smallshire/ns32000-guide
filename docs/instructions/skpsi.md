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

It takes 54 + 31*n* clocks to look at *n* bytes, not counting the setting up of registers {evidence}`measured`. National gives 51 + 30*n* {src}`ISR B-10`. The `U` option makes no
difference. A count of zero takes 11.

### Cost model

Use the measured figures as the whole time. For *n* = 0 use 16 clocks.

## Uses and pitfalls

- **Test F afterwards.** `BFS` means that it was found. Otherwise R1 points just past the end.
- **Without `U` or `W` it only counts,** and gives nothing that an addition couldn't.
- **To find any of several characters,** use {insn}`SKPST`.
- **`SKPSD U` finds a double word** in a table, at 4-byte steps.

## See also

{insn}`SKPST`, {insn}`CMPSi`, {insn}`MOVSi`, {insn}`FFSi`, [Strings and blocks](../guide/strings.md)
