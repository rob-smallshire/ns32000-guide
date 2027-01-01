# SKPST: Skip string, translating

```{instruction} SKPST
```

## Description

`SKPST` searches a string of bytes for any of several values. Each byte chooses an entry in a table, whose address is in R3, and that entry is compared with R4 {src}`ISR 5-149`. Otherwise it
works as {insn}`SKPSi`.

The string isn't changed.

## Examples

```{example} SKPST U
Find the first byte whose entry in the table equals R4.
```

```{example} SKPST W
Skip bytes whose entry equals R4. With a table that marks spaces and tabs, this finds the start of the next word.
```

## Timing

To look at *n* bytes, it takes 57 + 38*n* clocks, not counting the setting up of registers {evidence}`measured`. National gives 51 + 36*n* {src}`ISR B-10`. {insn}`SKPSi` takes 31 for each byte. `U` makes no difference, and a count of zero takes 13.

**On an NS32016 Rev. R** each element takes about 1.7 clocks longer {evidence}`measured`. See [Chip revisions](../timing/revisions.md).

### Cost model

Use the measured figures as the whole time.

## Uses and pitfalls

- **It suits the first stage of a compiler or assembler.** One table can give each character a class: letter, digit, space and so on. Put the class in R4, and `W` skips a
  run of it.
- **The table is 256 bytes,** unless you know that the larger values never occur.

## See also

{insn}`SKPSi`, {insn}`MOVST`, {insn}`CMPST`, [Strings and blocks](../guide/strings.md)
