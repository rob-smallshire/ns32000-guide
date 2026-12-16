# A decoding algorithm

This takes any instruction apart. It suits a disassembler or an emulator.

1. **Read the first byte,** and find the format from its low bits:

   | Low bits | Format |
   |---|---|
   | `1010` | 0 |
   | `0010` | 1 |
   | `10110` | 15 |
   | `00110` | 19, undefined |
   | `101110` | 8 |
   | Other `10` | The whole byte decides: `0E` 5, `4E` 6, `CE` 7, `3E` 9, `BE` 11, `FE` 12, `1E` 14, `8E` 18 |
   | `1111100`, `1111101`, `1111111` | 3 |
   | Other `1100`, `1101`, `1111` | 2 |
   | The rest | 4 |

2. **Read the rest of the basic instruction,** up to 3 bytes, and put it together with the first byte lowest.
3. **Find the instruction,** by its format and `op`. Check any bits that must have a fixed value.
4. **Reject an `i` of 10,** and any reserved value of a short field.
5. **Read the index bytes.** For the first general operand and then the second, read one if the mode is `111ss`. From now on use the base mode in that byte. It can't be `10100` or `111ss`.
6. **Read what each general operand adds,** the first and then the second: no, one or two displacements, or a constant. The length of a constant is the length of that *operand*, which may not be `i`.
7. **Read any other operands,** in the order that they are written.
8. **The next instruction follows immediately.**

The instruction table that this guide is built from, `data/instructions.tsv`, has what steps 3, 6 and 7 need.

## Example

The bytes `2E 93 E6 C1 08 80 64 05`:

```{bit-fields} The basic instruction
11100 | 5 | operand0
11010 | 5 | operand1
010 | 3 | operand2
0 | 1 | literal
11 | 2 | size
00 | 2 | literal
101110 | 6 | literal
```

| Step | Bytes | Meaning |
|---|---|---|
| 1 | `2E` | Ends in `101110`, so format 8 |
| 2 | `2E 93 E6` | The basic instruction is H'E6932E |
| 3 | | `op` is 0 and 00: {insn}`EXTi`. The register is `010`, R2 |
| 4 | | `i` is 11, so it is `EXTD` |
| 5 | `C1` | The first mode is `11100`, scaled by 1. The index byte is `11000`, memory space with FP, and `001`, R1 |
| 6 | `08` | The displacement of the first operand: `8(FP)[R1:B]` |
| | `80 64` | The second mode is `11010`, memory space with SB. Its displacement begins `10`, so it has two bytes: `100(SB)` |
| 7 | `05` | The length of the field |

Altogether: `EXTD R2, 8(FP)[R1:B], 100(SB), 5`.

(The displacement 100 needs two bytes, because one byte can't hold more than 63.)

## Printing it

To let an assembler give back the same bytes, a disassembler must show a displacement that is longer than it needs to be. [panasm](../software/index.md) writes a suffix for that, such as `*+10:W`.

Tables within a program, like those of {insn}`CASEi`, aren't instructions. No decoder can tell by itself. Follow the branches and calls from a known start, rather than reading from one end to the other.

## See also

[Map of the first byte](first-byte.md), [Formats](formats.md), [Displacements](displacements.md), [Undefined encodings](undefined.md), [Emulation](../emulation/index.md), [Custom slaves](custom-slaves.md), [Implied operands](implied-operands.md), [Emulation checklist](../emulation/checklist.md)
