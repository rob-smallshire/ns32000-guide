# Timing an emulator

How exact should it be? That depends on what the programs need.

| Method | Typical error | Work |
|---|---|---|
| A fixed time for each instruction | Large: 4 clocks or 90? | Little |
| National's formulas {src}`ISR B-1` | 10 to 50% too quick, as they leave out fetching | Some |
| The [cost model](../timing/cost-model.md) | 1 to 2% | Some |
| The [full model](../timing/full-model.md) | Less than 1% | More |

Few programs for these machines depend on exact times. Most exchange messages with a host, or use interrupts. But games and demonstrations may, and so do disc systems that copy bytes without checking.

## Doing without fetches is the worst mistake

National's formulas look complete, but they assume that each instruction is already in the queue. `MOVD R1, R0` is given as 3 clocks, and takes 4. `ADDD` of a four-byte constant is given as 8, and takes 12. Since simple instructions are
limited by the bus, whole programs come out too quick.

## Using the cost model

For each instruction, work out:

1. its length in bytes × 2, and 4 for each bus cycle of data
2. its execution time, from the [cost model](../timing/cost-model.md)

Add the larger, and the refill after a branch. This needs no state between instructions, so it can be worked out once when an instruction is first decoded. The exceptions depend on the data:

- Alignment of operands
- Shifts, {insn}`FFSi` and bit fields
- Division
- Length of strings and blocks
- Nearly all floating point

## Using the full model

[ns32k-probe](https://github.com/rob-smallshire/ns32k-probe) has it as a Python package, `ns32k_probe.timing`, without other dependencies. An emulator in Python can use it directly:

```python
from ns32k_probe.timing.bus import Board
from ns32k_probe.timing.chip import Chip
from ns32k_probe.timing.events import Operand, Step

chip = Chip(Board(refresh_count=0, bus_extra=0))
chip.run(Step(name="ADDi", address=0x1000, basic=2, size=4, operands=(
    Operand("relative", "read", size=4, address=0x2000, displacements=(1,)),
    Operand("register", "rmw", size=4))))
print(chip.time)
```

It prints 23: this first `ADDD 1(R0), R1` had to wait for its own bytes. In a long run, each takes 17.

Make one `Step` after executing each instruction, when its addresses and values are known. `events.py` explains the fields.

In another language, rewrite it. The model is about 750 lines, and its constants are in one table. Then compare with `timing-oracle.tsv`: see [Test data](test-data.md#testing-times).

## Keep the board apart

Wait states and {term}`refresh` belong to the machine, and not to the processor. Make them settings. Refresh holds the bus for a few clocks at intervals. To slow the clock by 4% instead is wrong for code that doesn't use the bus much.

## Interrupts and devices

A trap and its return cost about 150 clocks: see [How long a trap takes](../architecture/traps.md#how-long-a-trap-takes). An interrupt costs [about the same](../architecture/traps.md#how-long-an-interrupt-takes).

## See also

[Adapting to a board](../timing/boards.md), [The full model](../timing/full-model.md), [All the measurements](../timing/measurements.md)
