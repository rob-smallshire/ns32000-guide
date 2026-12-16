# ACB*i*: Add, compare and branch

```{instruction} ACBi
```

## Description

`ACBi` is a whole loop ending in one instruction. It adds a small constant to a counter, and branches back unless the counter has reached
zero {src}`ISR 5-11`.

The constant is from -8 to 7. The counter can be in a register or memory. With a byte or word operation, only
that much of the counter is used.

## Examples

```{example} ACBB -1, R0, *-3
:values: |
:  R0 | H'AAAAAA03 | H'AAAAAA02
The low byte isn't zero yet, so this goes back to the three-byte instruction before it.
```

```{example} ACBD 4, R2, *-10
:values: |
:  R2 | H'FFFFFFFC | H'00000000
Count up towards zero, in fours. This time it gets there, and the loop ends.
```

To do something R0 times:

```
loop:   ADDD    R1, R2
        ACBD    -1, R0, loop
```

## Timing

```{timings}
3 acb-t | ACBD 1, R1, *+3 | Taken | 27
3 acb-n | ACBD 1, R1, *+3 | Not taken | 18
```

**It is much quicker than National says**, at least when counting in a register.

### Cost model

Use the [shared model](../timing/cost-model.md), with these clocks for the operation {evidence}`modelled`:

| | Clocks |
|---|---|
| Taken | 11, then add the refill |
| Not taken | 9 |

We have timed only `ACBD`, and only in a register.

## What we learnt by measuring

`ACBD` in a register takes 5 to 7 clocks less than National's table gives {src}`ISR B-5`, whether it branches or not. When it doesn't, the table allows 18 clocks
for a counter in a register, and 16 plus the operand's own costs for one in memory. Perhaps a chip later than the one National timed has a quicker form for registers, but we can't
tell {evidence}`inferred`.

So `ACBD` beats `ADDQD`, `CMPQD` and `BNE`, its equivalent, on every count: 3 bytes instead of 6, and about 20 clocks instead of 27.

## Uses and pitfalls

- **Start the counter at the number of times to loop.** The test comes last, so the loop always runs once. Starting at zero gives 2³²
  times, so test for that first:

```
        CMPQD   0, R0
        BEQ     done
loop:   ADDD    R1, R2
        ACBD    -1, R0, loop
done:
```

- **The test is for zero, not for less than zero.** A step of -2 from an odd number misses zero.
- **No flags change,** so {flag}`C` can carry from one pass of a loop to the next. [Longer integers](../guide/long-integers.md) use this.
- **The counter can double as an index,** for an array that is read backwards: see the
  [cost model](../timing/cost-model.md#examples) for a loop that does.

## See also

{insn}`Bcond`, {insn}`ADDQi`, {insn}`CMPQi`, [writing loops](../guide/branches.md)
