# Displacements

A displacement is a signed number stored in an instruction. Addressing modes add one to a register, and branches add one to
the address of the instruction. It takes 1, 2 or 4 bytes, and the first bits say which {src}`ISR 4-9`:

| First byte | Bytes | Bits for the number | Range |
|---|---|---|---|
| `0xxxxxxx` | 1 | 7 | -64 to 63 |
| `10xxxxxx` | 2 | 14 | -8192 to 8191 |
| `11xxxxxx` | 4 | 30 | On the NS32016, -16,777,215 to 16,777,215 |

**The most significant byte comes first,** the opposite of data in memory.

| Number | Stored as |
|---|---|
| 8 | `08` |
| -4 | `7C` |
| 80 | `80 50` |
| 1000 | `83 E8` |
| -1000 | `BC 18` |

## Decoding

1. Read one byte. If its top bit is 0, the other seven are the number.
2. Otherwise, the next bit gives the length: 0 for two bytes, 1 for four.
3. Read the rest, most significant byte first, and drop the top two bits.
4. Extend the sign from the top bit that is left.

## Larger displacements

The four-byte form has room for more than National allowed on the NS32016. Later manuals allow -520,093,696 to
536,870,911, and reserve a first byte of `E0` {src}`ISM21 4-9`.

An NS32016 Rev. K doesn't trap when it meets a branch displacement beyond its range. It adds the displacement and keeps
the low 24 bits of the address {evidence}`measured`.

## Longer than necessary

A number may be stored in more bytes than it needs: `80 05` is a valid 5. Assemblers do this when they must fix a
displacement's length before they know its value. A disassembler should accept it, and if its output is to assemble
back to the same bytes, it must record the length.

## Cost

Each byte takes 2 clocks to fetch. A four-byte displacement in an addressing mode also adds 3 clocks to execution
{evidence}`modelled`. The other two lengths add nothing.

## See also

[Register relative](../addressing-modes/register-relative.md), [memory space](../addressing-modes/memory-space.md), {insn}`Bcond`
