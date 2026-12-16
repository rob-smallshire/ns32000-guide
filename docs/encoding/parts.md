# The parts of an instruction

An instruction takes from 1 to 25 bytes. It can start at any address. Its parts always come in this order {src}`ISR 4-10 to 4-14`:

| | Part | Bytes |
|---|---|---|
| 1 | **Basic instruction** | 1, 2 or 3 |
| 2 | **Index bytes,** for operands that use [scaled index](../addressing-modes/scaled-index.md) | 0 to 2 |
| 3 | **What the first general operand adds:** displacements or a constant | 0 to 8 |
| 4 | **What the second general operand adds** | 0 to 8 |
| 5 | **Other operands,** in the order that they are written | 0 to 4 |

Here is an instruction with all of them:

```{example} EXTD R2, 8(FP)[R1:B], 100(SB), 5
Copy 5 bits. The register R2 is part of the basic instruction.
```

## Byte order

There are two rules, and they are opposite:

- **The basic instruction is stored with its least significant byte first,** like data. The diagrams in this guide show the most significant bit at the left, so the first byte in memory is on the *right*.
- **Everything else is stored with its most significant byte first,** including constants.

```{example} MOVW H'1234, R0
The basic instruction is H'A015, stored as 15 A0. The constant H'1234 is stored as 12 34.
```

## First and second

When a basic instruction has two addressing mode fields, the first operand's is the more significant {src}`ISR 4-13`. It is always the operand that is written first.

Both index bytes come before either operand's displacements:

```{example} ADDD 4(R1)[R2:D], 8(R3)[R4:D]
The index bytes are 4A and 5C.
```

{insn}`SFSR` is a slight exception. Its only operand is in the second field, and the first field is zero.

## The longest instruction

Each operand can add an index byte and two displacements of four bytes. So two of them add up to 18, and make 21 with a basic instruction of three. A few instructions add another operand. {insn}`CMPMi`, {insn}`MOVMi`,
{insn}`EXTi` and {insn}`INSi` have a displacement as well, which can take four bytes, though it never needs more than one or two.

## See also

[Formats](formats.md), [Addressing modes](modes.md), [Displacements](displacements.md), [Data types and memory](../architecture/data.md)
