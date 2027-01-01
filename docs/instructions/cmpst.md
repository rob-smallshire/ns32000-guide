# CMPST: Compare strings, translating

```{instruction} CMPST
```

## Description

`CMPST` compares two strings of bytes, and translates each byte of string 1 through a table first {src}`ISR 5-45`. Bytes of string 2 aren't translated. R3 holds the address of the
table. Otherwise it works as {insn}`CMPSi`.

`U` and `W` test the byte of string 1 after translation.

## Examples

```{example} CMPST
Compare R0 bytes of string 1, translated, with string 2.
```

## Timing

For *n* pairs, it takes 59 + 51*n* clocks, not counting the setting up of registers {evidence}`measured`. National gives 53 + 47*n* {src}`ISR B-6`. {insn}`CMPSi` takes 43 for each pair. `U` makes no difference, and a count of zero takes 14.

**On an NS32016 Rev. R** each element takes about 2.5 clocks longer {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

Use the measured figures as the whole time.

## Uses and pitfalls

- **To ignore the case of letters,** use a table that makes them all lower case, and have string 2 in lower case already.
- **Since only string 1 is translated,** two strings that both need it can't be compared in one go. Translate one first with {insn}`MOVST`.

## See also

{insn}`CMPSi`, {insn}`MOVST`, {insn}`SKPST`, [Strings and blocks](../guide/strings.md)
