# Cost model

This page gives a way to work out, by hand, how long a sequence of NS32016 instructions takes. Every
instruction shares it. An instruction's own page adds only what is particular to that instruction.

## Two limits

The NS32016 does two things at once. It **executes** instructions, and it uses the **bus**, both to move
data and to fetch the instructions to come. Each instruction takes as long as the slower of the two:

> clocks = the larger of *execution* and *bus*, plus a *refill* if it branches

```{two-limits}
MOVD R1, R0 | 4 | 4
ADDD H'12345678, R0 | 9 | 12
ADDD 4(R3), R0 | 17 | 14
MOVD 1000(R3), R0 | 15 | 16
```

The second and fourth wait for the bus. The third is held up by its own execution. In the first, the two take equally long.

In principle the {term}`instruction queue` could even things out, by fetching ahead during a slow
instruction for the benefit of quick ones after it. In practice it hides only a few clocks, so the model
ignores it {evidence}`measured`.

## Bus time

| Use | Clocks |
|---|---|
| Fetching the instruction | 2 for each byte |
| Moving data | 4 for each {term}`bus cycle` |

A bus cycle moves one 16-bit word of memory, or one byte of it. So a byte takes one, a word takes one at
an even address and two at an odd one, and a double word takes two or three.

## Execution time

Add up:

1. **3 clocks** to decode the instruction
2. the **address** of each operand
3. the **transfer** of each operand in memory, once if it is only read or only written, and twice if it
   is both
4. the **operation**, from the instruction's own page
5. **1 clock** if the instruction moves any data to or from memory
6. **1 clock** if it is a *long* one, and the instruction before it isn't. The long ones are {insn}`MULi`, {insn}`MEIi`, the divisions, the shifts and {insn}`FFSi`

### Operands

Finding the address {evidence}`modelled`:

```{operand-costs} address
```

Moving the data {evidence}`modelled`:

```{operand-costs} transfer
```

The memory relative and external figures include reading the pointers, at even addresses. Those reads count
towards bus time too: two bus cycles for memory relative, and four for external.

### Instructions that give a whole time

The pages of floating-point instructions, and of a few others such as {insn}`FFSi`, give the whole time between
registers, with decoding included. Add only the operands, and the 1 clock for using memory.

## Branches

A branch takes its own execution time, and if taken a refill, because the instructions already fetched
are the wrong ones.

| Instruction | Execution, taken | Execution, not taken |
|---|---|---|
| `BR` | 12 | |
| `BEQ` and the other conditional branches | 12 | 7 |
| `ACBB`, `ACBW` or `ACBD`, counting in a register | 13 | 11 |

> refill = 3 + 4 for each bus cycle needed to fetch the target's {term}`basic instruction` and index bytes

That is 7 clocks if the target's first part is one word at an even address, and 11 if it spans two words.
A branch's bus time is 2 clocks a byte, like any other instruction's.

## Examples

**`ADDD 4(R3), R0`** is three bytes long, and reads a double word.

| | Clocks |
|---|---|
| Bus: 3 bytes × 2, and 2 cycles × 4 | 14 |
| Execution: decode 3, address 2, transfer 7, operation 4, memory 1 | **17** |

We measured 17.0.

**A loop that adds up an array** of double words, counting down from the last element:

```
loop:   ADDD    -4(R1)[R2:D], R0
        ACBD    -1, R2, loop
```

| Instruction | Bytes | Bus | Execution | Clocks |
|---|---|---|---|---|
| `ADDD` | 4 | 8 + 8 = 16 | 3 + (2 + 12) + 7 + 4 + 1 = 29 | 29 |
| `ACBD`, taken | 3 | 6 | 13 | 13 |
| Refill: a two-byte basic instruction and an index byte | | | | 11 |
| **Each element** | | | | **53** |

We measured 51.0 clocks for each element with the loop at an odd address, and **46.3 at an even one** {evidence}`measured`. So the rule is 4% too high for the first, and 14% for the second. The array itself was at an even address both times. The
[full model](full-model.md) says 51 for both. We don't know what saves 4 clocks: see [open questions](../open-questions/index.md#times-that-surprise-us).

Few differences are as bad as that. Most sequences come out much nearer.

## What the board adds

The figures so far are for the chip alone, with no wait states. A real board may slow the bus:

- **Wait states** lengthen every bus cycle. With *w* of them, a cycle takes 4 + *w* clocks, and fetching takes
  2 + *w*/2 a byte. Each bus cycle of a data transfer also adds *w* to the execution time {evidence}`inferred`.
- **An NS32082 MMU** does the same as one wait state when it translates an address
  {src}`ISR B-2` {evidence}`documented`.
- **Memory {term}`refresh`** takes the bus away at intervals. Code that is limited by the bus slows in proportion,
  while code limited by execution hardly notices. On our test board it costs about 3 clocks in every 71 of busy
  bus, or 4% {evidence}`measured`.

## How accurate it is

```{cost-accuracy}
```

The measurements include that board's refresh, which this model leaves out. So expect it to run about 2 to 4%
low for code that keeps the bus busy.

The model's clocks come from fitting the full timing model to these same loops. The fit shows that they
work together, not that the chip is built this way {evidence}`inferred`. The worst errors are in a push and a pop of the same stack, one straight after the other, which is quicker than the rule says, and in taken
branches with long displacements, which are slower. Comparing with memory, adding a byte to memory and counting in memory come out about 10% low.

The full model gains its accuracy by following the queue and the bus clock by clock, which needs a program.

## What it doesn't cover

- **Other processors.** The NS32008 and NS32032 have buses of a different width, and later processors
  have caches and pipelines.
- **Interrupts and the memory management instructions,** which we haven't measured.
- **Traps,** which take about 150 clocks with their return. See [How long a trap takes](../architecture/traps.md#how-long-a-trap-takes).
