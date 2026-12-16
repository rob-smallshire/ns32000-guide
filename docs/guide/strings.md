# Strings and blocks

Two sets of instructions work on runs of bytes, words or double words.

| | Block instructions | String instructions |
|---|---|---|
| | {insn}`MOVMi`, {insn}`CMPMi` | {insn}`MOVSi`, {insn}`CMPSi`, {insn}`SKPSi` and translating forms |
| Length | 1 to 16 bytes, fixed in the program | Any, worked out as it runs |
| Operands | Any addressing mode | Registers R0 to R4 |
| Can be interrupted | No | Yes |
| Overhead | About 30 clocks | 40 to 60 clocks, and setting up the registers |

## The registers

Every string instruction uses the same ones, so a program can do one after another without moving things about:

| Register | Holds |
|---|---|
| R0 | The number of elements left |
| R1 | The address of string 1 |
| R2 | The address of string 2, or the destination |
| R3 | A table, for the translating forms |
| R4 | A value to look for, with `U` or `W` |

R0, R1 and R2 are kept up to date as it goes. So afterwards they say where it stopped, and the next instruction can carry on from there. An interrupt can come between elements for the
same reason.

## Options

Write them as operands, in any order:

- **`U`, until:** stop when an element of string 1 equals R4. It looks for something.
- **`W`, while:** stop when an element of string 1 differs from R4. It skips something.
- **`B`, backward:** go down through memory. R1 and R2 start at the *last* elements.

When `U` or `W` is what stopped it, {flag}`F` is set and R1 points to the element that did it. Otherwise F is clear.

## Common jobs

| Job | Use |
|---|---|
| Copy a large block | `MOVSD`, then `MOVSB` for the last few bytes |
| Copy a small record of known length | `MOVMD` |
| Copy a string up to its end | `MOVSB U`, and then the terminator itself |
| Find the length of a string | `SKPSB U` |
| Find a character | `SKPSB U` |
| Skip spaces | `SKPSB W` |
| Remove spaces from the end | `SKPSB B, W` |
| Compare for equality | `CMPSD`, or `CMPMD` if short |
| Put in order | `CMPSB`, then `BHI` or `BLO` |
| Change case or character code | `MOVST` |
| Find any of several characters | `SKPST U` |
| Fill with one value | `MOVSD`, overlapping: see {insn}`MOVSi` |

Copy R5 bytes from R1 to R2, quickly:

```
        MOVD    R5, R0
        LSHD    -2, R0          ; whole double words
        MOVSD
        MOVQD   3, R0
        ANDD    R5, R0          ; and what is left
        MOVSB
```

Skip leading spaces, then find the end of the word. R1 is the text, and R0 its length:

```
        MOVD    32, R4          ; a space
        SKPSB   W
        BFC     empty           ; nothing but spaces
        MOVD    R1, R5          ; the word starts here
        SKPSB   U               ; and ends just before R1
        BR      word
empty:
word:
```

## Which is quickest

Copying 256 bytes between even addresses on an NS32016:

| | Clocks | Clocks a byte |
|---|---|---|
| `MOVSB` | 5,440 | 21 |
| `MOVSW` | 2,740 | 11 |
| `MOVSD` | 1,920 | 7.5 |
| `MOVMD` with 4 elements, 16 times over | 1,720 | 6.7 |

{evidence}`measured` for the instructions. The totals for `MOVSB` and `MOVMD` are multiplied up.

So the choice of length matters far more than the choice of instruction. The overhead of `MOVSi` is small once the string is more than a few elements long.

**Odd addresses cost about 4 clocks more** for each word or double word read or written at one. If both strings are odd, copy one byte first.

## Pitfalls

- **A count of zero is fine,** and takes about 12 clocks. A negative count isn't.
- **Check {flag}`F` to learn why it stopped.** Testing R0 isn't enough: a match on the last element leaves 1, but running out leaves 0, and so it is easy to be one out.
- **`MOVSi` with `U` doesn't copy the element that stopped it.** For a string that ends in a zero, store the zero afterwards at `0(R2)`.
- **`U` and `W` look at string 1 only,** after any translation.

## See also

{insn}`MOVSi`, {insn}`MOVST`, {insn}`CMPSi`, {insn}`CMPST`, {insn}`SKPSi`, {insn}`SKPST`, {insn}`MOVMi`, {insn}`CMPMi`
