# MMU registers

{insn}`LMR` loads them and {insn}`SMR` stores them. The instruction holds a four-bit number. The same number can mean different registers on different MMUs:

| Number | NS32082 | NS32382 | NS32532 | Purpose |
|---|---|---|---|---|
| 0 | `BPR0` | `BAR` | | [Breakpoint](debugging.md) address |
| 1 | `BPR1` | | | Breakpoint address |
| 2 | | `BMR` | | Breakpoint mask |
| 3 | | `BDR` | | Breakpoint data |
| 4, 5 | `PF0`, `PF1` | | | Program flow, withdrawn |
| 6 | | `BEAR` | | Address of a bus error |
| 8 | `SC` | | | Sequential count, withdrawn |
| 9 | | `MCR` | `MCR` | Control |
| 10 | `MSR` | `MSR` | `MSR` | Status |
| 11 | `BCNT` | `TEAR` | `TEAR` | Breakpoint count, or address that failed |
| 12 | `PTB0` | `PTB0` | `PTB0` | Level 1 table, supervisor mode |
| 13 | `PTB1` | `PTB1` | `PTB1` | Level 1 table, user mode |
| 14 | | `IVAR0` | `IVAR0` | Forget an address in map 0 |
| 15 | `EIA` | `IVAR1` | `IVAR1` | Address that failed, and forget; or forget in map 1 |

{src}`ISR 5-84` {src}`PRM 6-112` {src}`32532DS pdf 86`

**A disassembler has to know which MMU is meant.** `LMR` with number 11 is `BCNT` on one and `TEAR` on another.

National's instruction set manual was later retyped with 8 as the number of `MCR`. That is a mistake: it is 9 {src}`32532DS pdf 86`.

## NS32082

### PTB0 and PTB1

The physical address of a level 1 table. The lowest ten bits are always zero. Loading one makes the MMU forget every translation of that map.

### MSR

The same register controls the MMU and reports errors {src}`DB86 pdf 501`:

```{bit-fields} Memory management status register of the NS32082, high half
reserved | 9 | reserved
AI | 1 | operand2
UB | 1 | operand2
BEN | 1 | operand2
AO | 1 | operand0
DS | 1 | operand0
TS | 1 | operand0
TU | 1 | operand0
```

```{bit-fields} Memory management status register of the NS32082, low half
BST | 3 | operand2
EST | 3 | operand1
BD | 1 | operand2
ED | 1 | operand1
res | 1 | reserved
BN | 1 | operand2
TET | 3 | operand1
B | 1 | operand2
R | 1 | operand3
TE | 1 | operand1
```

| Field | Bits | Meaning |
|---|---|---|
| TE | 0 | An address couldn't be translated |
| R | 1 | Write 1 to clear the status fields |
| B | 2 | There has been a breakpoint |
| TET | 3 to 5 | Why translation failed. Bit 3: protection. Bit 4: level 1 invalid. Bit 5: level 2 invalid |
| BN | 6 | Which breakpoint register caused the break |
| ED | 8 | The access that failed was a read (1) or a write (0) |
| BD | 9 | The same for a breakpoint |
| EST | 10 to 12 | What kind of access failed |
| BST | 13 to 15 | The same for a breakpoint |
| TU | 16 | Translate addresses in user mode |
| TS | 17 | Translate addresses in supervisor mode |
| DS | 18 | Use `PTB1` for user mode |
| AO | 19 | Let user mode do what supervisor mode may |
| BEN | 20 | Enable breakpoints |
| UB | 21 | Only break in user mode |
| AI | 22 | Breakpoints abort (1) or interrupt (0) |

EST and BST use the same codes:

| Code | Kind of access |
|---|---|
| 0 | Fetching the next instruction |
| 1 | Fetching an instruction after a branch |
| 2 | Reading or writing an operand |
| 3 | Reading an operand that will be written back |
| 4 | Reading an address, for memory relative or external mode |

### EIA

Read it to find the virtual address that failed last. Bit 31 says which map was in use.

Write a virtual address to it, again with the map in bit 31, to make the MMU forget that page.

### PF0, PF1 and SC

These recorded the last two branches and the number of instructions between them. National's early manuals describe them, but
Rev. L of the chip dropped them, without saying why {src}`UI85 pdf 7`. Don't use them, and leave bits 23 to 25 of the MSR clear, which controlled them.

## NS32532

The control and status registers are separate {src}`32532DS pdf 9`.

**MCR:** TU, TS, DS and AO, in bits 0 to 3, with the same meanings as above.

**MSR:**

| Field | Bits | Meaning |
|---|---|---|
| TEX | 0 to 1 | 0: no error. 1: level 1 invalid. 2: level 2 invalid. 3: protection |
| DDT | 2 | The access was a read (0) or a write (1) |
| UST | 3 | It was in user mode (1) or supervisor mode (0) |
| STT | 4 to 7 | What kind of access it was |

**TEAR** holds the address that failed.

**IVAR0 and IVAR1** can only be written. They make the MMU forget an address in map 0 or 1.

The NS32532's breakpoint registers belong to the processor instead. Use {insn}`LPRi`.

## NS32382

Like the NS32532, with more: breakpoint registers of its own, and fields that record bus errors {src}`PRM 2-16`. The MCR has four more bits, for breakpoints.

## See also

{insn}`LMR`, {insn}`SMR`, [Address translation](translation.md), [Aborts](aborts.md), [Debugging](debugging.md), [Support chips](../chips/support-chips.md)
