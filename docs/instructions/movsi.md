# MOVS*i*: Move string

```{instruction} MOVSi
```

## Description

`MOVSi` copies a string of any length. Like all the string instructions, it takes its operands from registers {src}`ISR 5-104`:

| Register | Before | After |
|---|---|---|
| R0 | How many elements to copy, at most | How many are left |
| R1 | Where to copy from | The next element |
| R2 | Where to copy to | The next place |
| R4 | The value to match, for `U` or `W` | The same |

It copies one element at a time. The options change when it stops, and which way it goes:

| Option | Meaning |
|---|---|
| `B` | Backwards: R1 and R2 go down after each element |
| `U` | Until match: stop at an element equal to R4 |
| `W` | While match: stop at an element that isn't equal to R4 |

The element that stops it isn't copied. R1 is left pointing to it, and {flag}`F` is set. If the count runs out instead, F is cleared.

## Examples

```{example} MOVSB
Copy R0 bytes.
```

```{example} MOVSD B
Copy R0 double words backwards.
```

```{example} MOVSB U
Copy bytes until one equals the low byte of R4.
```

Copy a block of 1,000 bytes:

```
        ADDR    @250, R0        ; double words
        ADDR    from, R1
        ADDR    to, R2
        MOVSD
        BR      done
from:   .blkb   1000
to:     .blkb   1000
done:
```

## Timing

For *n* elements at even addresses, not counting the setting up of registers {evidence}`measured`:

| | Clocks | National |
|---|---|---|
| `MOVSB` or `MOVSW` | 39 + 21.1*n* | 18 + 19*n* |
| `MOVSD` | 39 + 29.4*n* | 18 + 27*n* |
| `MOVSB` or `MOVSW`, with `B`, `U` or `W` | 62 + 30.4*n* | 54 + 30*n* |
| `MOVSD`, the same | 61 + 36.2*n* | 54 + 38*n* |
| *n* = 0 | 9 to 15 | 18 or 54 |

**A word takes no longer than a byte,** and a double word only half as long again. So `MOVSD` copies a block nearly three times as fast as `MOVSB`.

An odd address costs 8 clocks more for each word or double word, if both strings are at one.

**On an NS32016 Rev. R** each element takes longer {evidence}`measured`: 1.2 to 1.9 clocks for bytes and words, 1 to 1.3 for double words, and about 2.3 for double words with an option. See [Chip revisions](../timing/revisions.md).

### Cost model

The figures in the table above are the model: they are the whole time, with decoding included. For *n* = 0 use 12 clocks.

## Uses and pitfalls

- **For up to 16 bytes, use {insn}`MOVMi`.** It needs no registers.
- **If the blocks overlap,** choose the direction so that nothing is overwritten before it is read. If the destination is higher, go backwards. R1 and R2 must then point to
  the *last* element of each.
- **To fill memory with one value,** store the first element and copy it along. Each element becomes the source of the next:

```
        MOVQD   0, 0(R1)        ; clear 100 double words at R1
        ADDR    4(R1), R2
        ADDR    @99, R0
        MOVSD
```

- **R0 mustn't be negative.** National doesn't define the result {src}`ISR 3-24`.
- **It can be interrupted** after any element, and then carries on from there. The registers hold its place.

## See also

{insn}`MOVST`, {insn}`MOVMi`, {insn}`SKPSi`, {insn}`CMPSi`, [Strings and blocks](../guide/strings.md)
