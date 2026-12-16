# Address translation

With translation on, every address that a program uses is a *virtual* address. The MMU turns it into a *physical* one, which goes to memory.

Memory is divided into *pages*. The MMU changes the number of the page, and leaves the position within it alone. This page describes the NS32082, whose pages are 512 bytes.

## The path of an address

```{bit-fields} A 24-bit virtual address
index 1 | 8 | operand0
index 2 | 7 | operand1
offset | 9 | operand2
```

There are two levels of table, both in physical memory {src}`DB86 pdf 498`:

1. A page table base register, `PTB0` or `PTB1`, holds the address of the *level 1 table*. This has 256 entries. *Index 1* chooses one.
2. That entry holds the address of a *level 2 table*, with 128 entries. *Index 2* chooses one.
3. That entry holds the address of the page. *Offset* is the byte within it.

Every entry is a double word. A level 1 table takes 1 KB, and must start at a multiple of that. A level 2 table takes 512 bytes, which is one page.

**Two levels save space.** To map all 16 MB takes 128 KB of level 2 tables. But most programs use only a little of that, and the level 1 entries for the rest are just marked as invalid.

## A page table entry

Both levels have the same form:

```{bit-fields} A page table entry of the NS32082
MS | 1 | operand3
reserved | 7 | reserved
page frame number | 15 | operand0
user | 2 | operand2
res. | 2 | reserved
M | 1 | operand1
R | 1 | operand1
PL | 2 | operand2
V | 1 | operand1
```

| Field | Bits | Meaning |
|---|---|---|
| V | 0 | Valid. If it is clear, using the entry causes an [abort](aborts.md) |
| PL | 1 to 2 | [Protection level](protection.md) |
| R | 3 | Referenced. The MMU sets it when the page is used |
| M | 4 | Modified. The MMU sets it when the page is written. Level 2 only |
| User | 7 to 8 | Free for the operating system |
| Page frame number | 9 to 23 | Bits 9 to 23 of the physical address |
| MS | 31 | Bit 24 of the physical address, so that there can be 32 MB |

{src}`DB86 pdf 497`

So the entry for a page at address *p* is *p* with some flags added to its lowest bits.

If V is clear, the operating system may use the rest for itself, except PL. It can say where on a disc the page is, for example.

## Worked example

`PTB0` holds H'10000. What does virtual address H'012345 become?

| | | |
|---|---|---|
| Address | `0000 0001` `0010 001` `1 0100 0101` | |
| Index 1 | 1 | Read the entry at H'10000 + 1 × 4 |
| It contains | H'00010407 | Valid. The level 2 table is at H'10400 |
| Index 2 | H'11 | Read the entry at H'10400 + H'11 × 4 = H'10444 |
| It contains | H'0007A007 | Valid. The page is at H'7A000 |
| Offset | H'145 | The physical address is **H'7A145** |

## Two address spaces

The MMU can use one map for everything, or a second for user mode {src}`DB86 pdf 497`:

| `DS` in the MSR | Supervisor mode | User mode |
|---|---|---|
| 0 | `PTB0` | `PTB0` |
| 1 | `PTB0` | `PTB1` |

With `DS` set, each program can have all 16 MB to itself. To change from one program to another, the operating system loads `PTB1`.

The two halves of translation are turned on separately, by `TS` for supervisor mode and `TU` for user mode.

## Building a map

This gives supervisor mode a map of the first 64 KB in which every physical address equals its virtual address. The tables are at H'10000 and H'10400:

```
        ADDR    @H'10000, R1    ; clear the level 1 table: nothing is valid
        ADDR    @256, R0
clear:  MOVQD   0, 0(R1)
        ADDQD   4, R1
        ACBD    -1, R0, clear

        ADDR    @H'10400, R1    ; fill the level 2 table
        MOVQD   7, R2           ; page 0: valid, full access
        ADDR    @128, R0
fill:   MOVD    R2, 0(R1)
        ADDD    512, R2         ; the next page
        ADDQD   4, R1
        ACBD    -1, R0, fill

        MOVD    H'10407, @H'10000       ; level 1, entry 0
        ADDR    @H'10000, R0
        LMR     PTB0, R0
        MOVD    H'20000, R0     ; TS: translate in supervisor mode
        LMR     MSR, R0
```

The program that does this must itself be in the part that is mapped, or its next instruction will abort. So must its stack and the
[dispatch table](../architecture/traps.md#the-dispatch-table).

## The translation buffer

Reading two table entries for every access would be far too slow. The MMU remembers the last 32 pages that it translated. National says that it finds 97% of addresses there, or more, in one clock
{src}`DB86 pdf 502`. Otherwise the search takes up to 20 clocks {src}`DPVM84 pdf 15`.

**The MMU doesn't notice when a table changes.** After changing a valid entry, tell it to forget the old one, by writing the virtual address to `EIA` with {insn}`LMR`. To forget a
whole map, load `PTB0` or `PTB1` again, even with the same value.

Turning translation off and on doesn't forget anything.

## On later MMUs

The NS32382 and NS32532 translate all 32 bits, with pages of 4 KB and 1,024 entries in each table {src}`32532DS pdf 13`:

```{bit-fields} A 32-bit virtual address
index 1 | 10 | operand0
index 2 | 10 | operand1
offset | 12 | operand2
```

```{bit-fields} A level 2 page table entry of the NS32532
page frame number | 20 | operand0
user | 3 | operand2
M | 1 | operand1
R | 1 | operand1
CI | 1 | operand3
reserved | 3 | reserved
PL | 2 | operand2
V | 1 | operand1
```

M and R have moved, to bits 8 and 7. CI tells the processor not to keep the page in its caches, as for a device's registers. So tables made for an NS32082 don't work here.

## See also

{insn}`LMR`, {insn}`SMR`, [Protection](protection.md), [MMU registers](registers.md), [Aborts](aborts.md)
