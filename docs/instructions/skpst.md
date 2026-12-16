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

We haven't timed it. National gives 51 + 36*n* clocks to look at *n* bytes {src}`ISR B-10`, against 51 + 30*n* for {insn}`SKPSi`.

### Cost model

To keep in step with the other string instructions, use 54 + 37*n* clocks as the whole time {evidence}`inferred`.

## Uses and pitfalls

- **It suits the first stage of a compiler or assembler.** One table can give each character a class: letter, digit, space and so on. Put the class in R4, and `W` skips a
  run of it.
- **The table is 256 bytes,** unless you know that the larger values never occur.

## See also

{insn}`SKPSi`, {insn}`MOVST`, {insn}`CMPST`, [Strings and blocks](../guide/strings.md)
