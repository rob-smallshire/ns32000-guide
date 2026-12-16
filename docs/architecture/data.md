# Data types and memory

## Lengths

| Name | Suffix | Bits | Holds |
|---|---|---|---|
| Byte | B | 8 | Integer, character, two decimal digits |
| Word | W | 16 | Integer, four decimal digits |
| Double word | D | 32 | Integer, address, eight decimal digits |
| Quad word | | 64 | The long operand of `MEID` and `DEID` |
| Single precision | F | 32 | Floating-point number |
| Double precision | L | 64 | Floating-point number |

On the NS32000 a *word* is 16 bits, as on the PDP-11 and the 68000.

There are smaller things too: [bits and bit fields](../guide/bits.md), of 1 to 32 bits, starting at any bit of memory.

## The order of bytes

Data in memory is **little-endian**. A number's address is that of its *least* significant byte {src}`ISR 2-18`. So after
`MOVD H'12345678, @H'1000`:

```{memory-picture}
H'1003 | 12 | operand1
H'1002 | 34 | operand1
H'1001 | 56 | operand1
H'1000 | 78 | operand1
```

Reading a byte or word at the same address gives the low part of the number, with no arithmetic.

**Inside instructions, the order is the other way round.** [Displacements](../encoding/displacements.md) and
[immediate](../addressing-modes/immediate.md) operands have their most significant byte first. So the same number appears both ways round in a program that
contains the instruction above. Remember it when searching old code for a constant.

## Signed and unsigned

Signed integers are in two's complement. Most instructions don't care whether a number is signed:

| | Instructions |
|---|---|
| The same for both | `ADDi`, `SUBi`, `MULi`, moves, logic |
| Signed | `DIVi`, `MODi`, `QUOi`, `REMi`, `ASHi`, `MOVXiD`, `BGT` and its relatives |
| Unsigned | `MEIi`, `DEIi`, `LSHi`, `MOVZiD`, `BHI` and its relatives |

## Packed decimal

`ADDPi` and `SUBPi` work on *packed decimal*: two digits to a byte, the more significant in the upper half. The number 1984 is the word H'1984. There
is no sign {src}`ISR 3-7`.

## Alignment

Operands may start at any address {src}`ISR 2-19`. Only page tables must be aligned.

But it costs time. The NS32016 reads memory 16 bits at a time, from an even address. A word at an odd address needs two
{term}`bus cycles <bus cycle>` instead of one, and a double word three instead of two, at about 4 clocks each. See the
[cost model](../timing/cost-model.md#bus-time).

**Keep words and double words at even addresses,** and the stack pointer too. For programs that may run on an NS32032 or NS32532, with a 32-bit bus, align
double words to multiples of four.

## Addresses

An address is 32 bits, but the NS32016 has wires for only 24, so it reaches 16 MB. National says not to rely on what happens
beyond that {src}`ISR 2-17`.

Input and output devices appear as memory. There are no special instructions for them. Three places are used by the processor itself {src}`ISR 2-24`:

| Address | Use |
|---|---|
| 0 | Execution starts here after a reset |
| H'FFFE00 | Read when an interrupt is accepted, for its number |
| H'FFFF00 | Read when a non-maskable interrupt is accepted. The value is ignored |

On processors with 32 address lines, the last two are at H'FFFFFE00 and H'FFFFFF00 {src}`32532DS pdf 33`.

## See also

[Registers](registers.md), [bits and bit fields](../guide/bits.md), [longer integers](../guide/long-integers.md)
