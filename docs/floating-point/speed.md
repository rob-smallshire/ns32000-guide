# Speed

These figures are for an NS32081 with an NS32016, in clocks of the processor. We measured them on a Rev. D. With a Rev. E and an NS32016 Rev. R, most instructions take 1 to 7 clocks longer: see [Chip revisions](../timing/revisions.md). Later FPUs are [much quicker](fpus.md#speed).

| Between registers | Single | Double | National |
|---|---|---|---|
| {insn}`MOVf` | 26 | 26 | 27 |
| {insn}`NEGf` {insn}`ABSf` | 28 | | 24 |
| {insn}`ADDf` {insn}`SUBf` | 31 to 75 | 31 to 75 | 74 |
| {insn}`MULf` | 49 or 53 | 67 | 48 or 62 |
| {insn}`DIVf` | 32, or 79 to 87 | 108 to 116 | 89 or 119 |
| {insn}`CMPf` | 32 to 46 | 33 to 46 | 49 |
| {insn}`MOVFL` | 30 | | 26 |
| {insn}`MOVLF` | | 33 | 27 |
| {insn}`MOVif`, double word | 47 to 79 | | 59 |
| {insn}`TRUNCfi` {insn}`ROUNDfi`, double word | 60 to 73 | 64 to 73 | 70 |
| {insn}`FLOORfi`, double word | 66 to 84 | 66 to 84 | 70 |

{evidence}`measured`

Three things stand out:

- **Adding is often slower than multiplying.**
- **Double precision costs nothing extra to add, and a quarter more to multiply.** In registers, there is little reason not to use it.
- **Even the quickest takes 26 clocks.** Most of that is the processor and the FPU talking to each other.

At 6 MHz, an addition and a multiplication together take about 20 microseconds. That is roughly 50,000 of each a second, before counting the rest of the loop.

## Shifting

Many of the differences come from how far the FPU must shift a number. One rule fits nearly all of them {evidence}`modelled`:

> shift(*s*) = the remainder of *s* ÷ 8, plus the whole part of *s* ÷ 8

| *s* | 0 | 1 | 2 | 4 | 7 | 8 | 9 | 15 | 16 | 24 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| shift(*s*) | 0 | 1 | 2 | 4 | 7 | 1 | 2 | 8 | 2 | 3 | 10 |

It looks as if the FPU can shift by 8 places or by 1 in a clock {evidence}`inferred`.

The pages on {insn}`ADDf`, {insn}`MOVif` and the others show where it applies.

## Operands in memory

The processor has to fetch the operand and pass it on. Add [its own cost](../timing/cost-model.md#operands), as for any instruction, and then this for the passing
{evidence}`modelled`:

```{model-clocks}
slave.load | Source in memory, single
slave.load + slave.load.more | Source in memory, double
slave.store | Destination in memory, single
slave.store + slave.store.more | Destination in memory, double
```

With a one-byte displacement and an even address, we measured these as the whole difference:

| In memory | Single | Double | National |
|---|---|---|---|
| Source | 17.5 | 33 | 12 or 23 |
| Destination of `MOVf` | 23 | 38 | 11 or 22 |

An odd address adds 4 clocks to a single, and 8 or 9 to a double.

An integer needs none of this. Take 2 clocks off its own cost as the source of {insn}`MOVif`, and 3 off as the result of {insn}`TRUNCfi` and the like.

For a destination that is read as well as written, such as that of `ADDF F1, 4(R3)`, the model falls a little short. We measured 43 or 44 clocks more than between registers, or 49 at an odd address. In double precision it is 73.

**So keep numbers in registers.** It takes less time to add two than to fetch and store them.

## Does the processor wait?

It does. On an NS32016, instructions after a floating-point one don't start until it has finished, even if they need nothing from it {evidence}`measured`. There is no point in
rearranging code so that integer work overlaps.

## How these were measured

Each figure is the difference between two programs that differ by one instruction, repeated many times. [Timing](../timing/index.md) explains more.

## See also

[Cost model](../timing/cost-model.md), [Differences between FPUs](fpus.md), [Floating-point programs](../guide/floating-point.md)
