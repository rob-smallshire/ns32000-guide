# Adapting to a board

The [cost model](cost-model.md) is for an NS32016 whose memory is fast enough. Four things change that, besides the [revision of the chips](revisions.md).

## Clock speed

The figures are in clocks, so divide by the frequency. At 6 MHz, 17 clocks take 2.83 µs. At 10 MHz they take 1.7 µs, if the memory can keep up. On [Acorn's 10 MHz board](../systems/acorn-32016.md#a-10-mhz-board), with 150 ns memory, it does: every instruction we timed took the same number of clocks as at 6 MHz, except where the chips' revisions differ {evidence}`measured`. See [Chip revisions](revisions.md).

The crystal usually has twice the frequency of the processor: the NS32201 clock chip halves it.

## Wait states

A slow memory makes the processor wait during each bus cycle. With *w* wait states:

| | Clocks |
|---|---|
| Fetching instructions | (4 + *w*) ÷ 2 for each byte |
| Each bus cycle of data | 4 + *w* |
| Execution | *w* more for each bus cycle of data |

This follows from how the bus works {evidence}`inferred`. Our board has none, so we haven't tested it.

Take `ADDD 4(R3), R0`, with three bytes and two cycles for data:

| Wait states | Bus | Execution | Clocks |
|---|---|---|---|
| 0 | 6 + 8 = 14 | 17 | **17** |
| 1 | 7.5 + 10 = 17.5 | 19 | **19** |
| 2 | 9 + 12 = 21 | 21 | **21** |

And `ADDD R1, R0`, with two bytes: 4, 5 and 6 clocks. Short instructions suffer most.

Boards often have different wait states for RAM, ROM and devices. Use the figure for where the program is to fetch instructions, and for where the data is to move it.

## Memory management

An [NS32082](../memory-management/index.md) adds one clock to every bus cycle, as it translates the address {src}`ISR B-2`. Count it as one more wait state. Looking in the page tables takes longer, but it is rare.

National timed seven benchmarks with and without one, at 10 MHz without wait states {src}`AN464 1-2`:

| | NS32016 | NS32032 |
|---|---|---|
| Time added by the MMU | 6 to 19% | 5 to 14% |
| … to a loop that uses only registers | 0.6% | 0.4% |

The first row is what to expect of a real program. The second shows that fetching can hide the extra clock, if instructions are long.

## Refresh

Dynamic RAM must be refreshed. How that slows the processor depends on the board's circuit:

| Method | Effect |
|---|---|
| Stealing the bus at intervals, as on our board | Code limited by the bus slows in proportion. On ours, at most 4% |
| Using gaps between the processor's accesses | Little or none |
| An interrupt and a program | A regular pause |

To work out the first, find the interval in clocks, and how many clocks the bus is held. Ours loses 3 clocks in every 71 while the bus is busy. The counter asks after 64, and then has to wait for the request to be served. See [Acorn's board](../systems/acorn-32016.md#refresh).

It matters most to straight, simple code, which keeps the bus busy. A long multiplication hardly notices.

## Other processors

| | Bus | What to expect |
|---|---|---|
| NS32008 | 8 bits | Twice as many bus cycles. Fetching takes 4 clocks a byte |
| NS32016 | 16 bits | |
| NS32032 | 32 bits | Half as many for aligned double words. Fetching takes 1 clock a byte |
| NS32332 and later | 32 bits | The execution times are different too. The figures here don't apply |

The first three have the same execution unit, so the operations should take the same time. National says so of the NS32016 and NS32032, and its benchmarks took 8 to 32% longer on the NS32016 {src}`AN464 2`.

## Measuring your own board

A few loops are enough to check a board against this. Use one that only fetches, one that moves data, and one that only executes:

| Loop of | Without waiting | With 1 wait state |
|---|---|---|
| `MOVD R1, R0` | 4 | 5 |
| `MOVD 4(R3), R0` | 15 to 16 | 17.5 to 18 |
| `MULD R1, R0` | 86 to 89 | The same |

Repeat the instruction many times in the loop, so that the branch matters little. If the first is slower than the table in proportion to the last, there are wait states. If all are a few per cent slower, suspect refresh.

## See also

[Cost model](cost-model.md), [The full model](full-model.md), [Chips](../chips/index.md), [Systems](../systems/index.md)
