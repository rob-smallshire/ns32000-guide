# MOVST: Move string, translating

```{instruction} MOVST
```

## Description

`MOVST` copies a string of bytes, and translates each one through a table on the way {src}`ISR 5-104`. Each byte of the source, as an unsigned number from 0 to 255, chooses a
byte of the table. That is what it copies.

| Register | Use |
|---|---|
| R0 | How many bytes to copy, at most |
| R1 | Where to copy from |
| R2 | Where to copy to |
| R3 | The table, up to 256 bytes |
| R4 | The value to match, for `U` or `W` |

Otherwise it works as {insn}`MOVSi`, with the same options. `U` and `W` test the byte *after* translation.

## Examples

```{example} MOVST
Translate R0 bytes.
```

```{example} MOVST U
Translate until a byte becomes equal to R4.
```

The binary number in R0, from 0 to 15, as a hexadecimal digit, and the same for a whole string of them:

```
        MOVB    digits[R0:B], R5        ; one digit

        ADDR    digits, R3              ; R0 digits, from R1 to R2
        MOVST
        BR      done
digits: .byte   '0123456789ABCDEF'
done:
```

## Timing

For *n* bytes, it takes 61 + 37*n* clocks, not counting the setting up of registers {evidence}`measured`. National gives 54 + 36*n* {src}`ISR B-8`. `U` makes no difference, and a count of zero takes 12.

**On an NS32016 Rev. R** each element takes about 2.2 clocks longer {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

Use the measured figures as the whole time. For *n* = 0 use 12 clocks.

## Uses and pitfalls

- **Change between character codes,** such as ASCII and EBCDIC, or make letters lower case.
- **Both strings can be the same,** to translate in place: set R2 equal to R1.
- **The table needn't have 256 entries** if you know that the larger values never occur.
- **`U` can stop at a whole class of characters.** Give them all the same entry in the table, and put that value in R4. {insn}`SKPST` does the same without copying.

## See also

{insn}`MOVSi`, {insn}`SKPST`, {insn}`CMPST`, [Strings and blocks](../guide/strings.md)
