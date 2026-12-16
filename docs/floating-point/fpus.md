# Differences between FPUs

| | NS32081 | NS32381 | NS32580 |
|---|---|---|---|
| Registers | Eight of 32 bits | Eight of 64 bits | Eight of 64 bits |
| Doubles in registers | Four | Eight | Eight |
| Bus to the processor | 16 bits | 16 or 32 bits | 32 bits |
| Works with | Any CPU but the NS32532 | Any CPU | NS32532 |
| Extra instructions | | {insn}`DOTf` {insn}`POLYf` {insn}`SCALBf` {insn}`LOGBf` | {insn}`MACf` {insn}`SQRTf` |
| Infinities and NaNs | Trap | Trap | Accepted, if enabled |
| Denormalised numbers | Trap | Trap | Trap |

{src}`32381DS pdf 1, 6, 8` {src}`32580DS pdf 31`

**NS32081.** The first, and at first called the NS16081. Most machines with an NS32016 or NS32032 that have an FPU at all have this one.

**NS32381.** A CMOS replacement. A pin on it turns the new instructions on, so a board may not allow them.

**NS32580.** Not an FPU by itself. It is a controller that connects an NS32532 to a Weitek WTL 3164 chip, which does the arithmetic.

**NS32181.** For the embedded processors {src}`32181DS`. Its instructions are those of the NS32381.

Programs for the NS32081 work on all of them. The results are the same, though TT may name a different exception if there are two at once.

The four instructions of the NS32381 aren't on the NS32580, nor the other way about. A program that uses either isn't portable.

## New fields in the FSR

On the NS32381 and NS32580, bit 16 is set whenever a floating-point register changes. An operating system can clear it and look later, to see whether the registers need saving
{src}`32381DS pdf 7`.

The NS32580 has many more. They are all zero after reset, which makes it behave as an NS32081 {src}`32580DS pdf 7, 8`:

| Bit | Name | If set |
|---|---|---|
| 17 | ROE | NaNs are accepted as operands |
| 18 | IVE | An invalid operation gives a NaN instead of a trap |
| 19 | DZE | Division by zero gives infinity instead of a trap |
| 20 | OVE | An overflow gives infinity, or the largest number, instead of a trap |
| 21 | IOE | An integer overflow gives the largest or smallest integer instead of a trap |
| 22 to 26 | ROF, IVF, DZF, OVF, IOF | Flags to say that each of those has happened |

Note that 1 turns a trap *off* here, but turns it *on* for UEN and IEN.

## Speed

Clocks between registers. They aren't all measured in the same way. The NS32081's include decoding by an NS32016. The others are National's, and count only the FPU's part.

| | NS32081 | NS32381 | NS32580 |
|---|---|---|---|
| `ADDF` | 54 to 75 | 42 | 13 |
| `ADDL` | 54 to 75 | 42 | 13 |
| `MULF` | 53 | 31 | 13 |
| `MULL` | 67 | 38 | 13 or 15 |
| `DIVF` | 79 to 87 | 56 | 29 or 43 |
| `DIVL` | 108 to 116 | 70 | 43 or 71 |
| `MOVF` | 26 | 11 | 13 |

{src}`32381DS pdf 29` {src}`32580DS pdf 31`

The later two can also start on an instruction before the last has finished. So the NS32580 can complete an addition or multiplication every 2 clocks, if each is ready in time. It also runs at
several times the clock speed of an NS32081.

## See also

[Registers and status](registers.md), [Speed](speed.md), [Chips](../chips/index.md)
