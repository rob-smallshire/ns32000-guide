# CMPS*i*: Compare strings

```{instruction} CMPSi
```

## Description

`CMPSi` compares two strings, element by element, until it finds a pair that differ or the count runs out {src}`ISR 5-45`.

| Register | Before | After |
|---|---|---|
| R0 | How many pairs to compare, at most | How many are left, counting the pair that stopped it |
| R1 | String 1 | The element that stopped it, or the next if none did |
| R2 | String 2 | The same |
| R4 | The value to match, for `U` or `W` | The same |

With the option `U`, it also stops when an element of string 1 equals R4, and with `W` when one doesn't. With `B` it goes backwards, as for {insn}`MOVSi`.

There are three ways for it to end. Test them in this order:

| F | Z | What happened |
|---|---|---|
| 1 | 1 | `U` or `W` stopped it. The strings were equal up to there |
| 0 | 1 | The count ran out. The strings are equal |
| 0 | 0 | It found a difference. {flag}`N` and {flag}`L` say which element is greater |

## Examples

```{example} CMPSB
Compare R0 bytes.
```

```{example} CMPSB U
Compare until a byte of string 1 equals R4, or the strings differ.
```

Compare two strings that each end in a zero byte, as C does:

```
        MOVQD   -1, R0
        LSHD    -1, R0          ; the longest count: 2,147,483,647
        MOVQD   0, R4
        CMPSB   U
        BFC     differ          ; F = 0: they differ
        CMPB    0(R1), 0(R2)    ; string 1 has ended. Has string 2?
        BEQ     equal
differ:                         ; BHI here means that string 1 is greater
```

## Timing

For *n* equal pairs at even addresses, not counting the setting up of registers {evidence}`measured`:

| | Clocks | National |
|---|---|---|
| `CMPSB` or `CMPSW` | 58 + 43*n* | 53 + 41*n* |
| `CMPSD` | 57 + 52*n* | 53 + 49*n* |
| *n* = 0 | 12 to 15 | 53 |

`U` and `W` add only a clock or two to the whole. If it stops at a difference, add about 25 to the time for the pairs before it. If both strings are at odd addresses, add 9 for each pair of words or double words.

**On an NS32016 Rev. R** each element takes longer {evidence}`measured`: about 2.5 clocks for bytes and words, and 1 to 1.7 for double words. See [Chip revisions](../timing/revisions.md).

### Cost model

Use the measured figures as the whole time. For *n* = 0 use 15 clocks.

## Uses and pitfalls

- **To test for equality, use `CMPSD`,** which takes 13 clocks a byte against 43.
- **To put strings in order, use `CMPSB`** and then an unsigned branch, `BHI` or `BLO`.
- **For up to 16 bytes, {insn}`CMPMi`** needs no registers, and takes 16 clocks a byte instead of 43.
- **The flags are right even if R0 starts at zero.** {flag}`Z` is set, since two empty strings are equal.

## See also

{insn}`CMPST`, {insn}`CMPMi`, {insn}`SKPSi`, {insn}`MOVSi`, [Strings and blocks](../guide/strings.md)
