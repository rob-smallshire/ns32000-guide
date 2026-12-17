# Bits and bit fields

The NS32000 can address any single bit, or any group of up to 32 neighbouring bits, in a register or in memory.

| To do this | One bit | A field of bits |
|---|---|---|
| Read it | {insn}`TBITi` | {insn}`EXTi`, {insn}`EXTSi` |
| Write it | {insn}`SBITi` (to 1), {insn}`CBITi` (to 0) | {insn}`INSi`, {insn}`INSSi` |
| Invert it | {insn}`IBITi` | |
| Set or clear it as a lock | {insn}`SBITIi`, {insn}`CBITIi` | |
| Find the next 1 | {insn}`FFSi` | |
| Turn its place into a number | {insn}`CVTP` | |

## A base and an offset

A bit's place is given by two operands: a **base**, which is a register or a memory address, and an **offset**,
which counts bits from bit 0 of the base. Bit 0 is the least significant. A field is named by the place of
its lowest bit, and its length.

**In a register,** the offset is simply the bit number, 0 to 31. Anything else is undefined, and so is a field that runs off
the top of the register {src}`ISR 3-18, 3-21`. A Rev. K uses only the low five bits of the number {evidence}`measured`.

**In memory,** the offset can be any signed number, so a base can have up to 2³¹ bits on either side of it {src}`ISR 3-19`:

> byte address = base + (offset DIV 8)
>
> bit within that byte = offset MOD 8

Here DIV and MOD round down, as {insn}`DIVi` and {insn}`MODi` do. So an offset of -1 is bit 7 of the byte below the base.

| Base address | Offset | Byte | Bit |
|---|---|---|---|
| 1000 | 0 | 1000 | 0 |
| 1000 | 28 | 1003 | 4 |
| 1003 | -13 | 1001 | 3 |

This order suits little-endian numbers. Bit 12 of the word at 1000 is also bit 12 counted from address 1000.

**The base isn't an operand to be read.** It only says where to count from. If it is a register, the bit is *in* the register; to use
an address that a register holds, write `0(R1)`. See [access classes](../addressing-modes/access-classes.md).

## Fields longer than 25 bits

A field in memory must lie within four neighbouring bytes, because the processor always reads a whole {term}`double word`, starting at the
byte that holds the field's lowest bit. A field of 25 bits or fewer always fits. A longer one fits only if it starts low enough
in its byte {src}`ISR 3-22`:

| Length | Highest starting bit |
|---|---|
| Up to 25 | 7 |
| 26 | 6 |
| 28 | 4 |
| 32 | 0 |

On an NS32016 Rev. K a longer one is cut off: {insn}`EXTSi` fills the missing bits with copies of the last one it has, and {insn}`INSSi` leaves the fifth byte alone {evidence}`measured`.

That reading has other effects:

- Extracting a field near the end of memory, or of a page, touches bytes beyond the field.
- Inserting one writes all four bytes back, even for a single bit. Don't use {insn}`INSi` or {insn}`INSSi` on device registers,
  or where another processor may change a neighbouring field at the same time {src}`ISR 3-22`.

## Choosing a form

- **The place is fixed:** use {insn}`EXTSi` and {insn}`INSSi`, which hold an offset of 0 to 7 and the length in the instruction. For a later bit,
  add to the base address: bit 20 of `0(R1)` is bit 4 of `2(R1)`.
- **The place varies, or the field is in a register above bit 7:** use {insn}`EXTi` and {insn}`INSi`, which take the offset from a register.
- **Whole bytes and words:** {insn}`MOVZiD` is quicker than any of them.

## An array of packed fields

To fetch element R0 of an array of 5-bit numbers at `table`:

```
        MOVD    R0, R1
        MULD    5, R1           ; bits before the element
        EXTD    R1, table, R2, 5
        BR      done
table:  .blkb   20
```

## A lock

{insn}`SBITIi` sets a bit and reports its old value, and no other processor can get in between. So only one can find it clear:

```
wait:   SBITIB  0, lock         ; try to take the lock
        BFS     wait            ; F was set: someone else has it
        ; ... use what the lock protects ...
        CBITIB  0, lock         ; release it
        BR      done
lock:   .byte   0
```

## Speed

- A field's length makes no difference to the time, but its offset does: see {insn}`EXTi`.
- A single bit is much quicker in a register, at about 7 to 12 clocks, than in memory, at 26 to 33 {evidence}`measured`.
