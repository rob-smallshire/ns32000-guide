# Writing fast code

What makes an NS32016 program fast, roughly in order of importance. The figures are in clocks, from our measurements {evidence}`measured`. [Timing](../timing/index.md) has the details.

## Keep data in registers

Nearly every other piece of advice is smaller than this one.

| | Clocks |
|---|---|
| `ADDD R1, R0` | 4 |
| `ADDD 4(R3), R0` | 17 |
| `ADDD R1, 4(R3)` | 24 |

There are eight registers, and eight more for floating point. Give them to what is used in the innermost loop. {insn}`SAVE` and {insn}`RESTORE` around a loop pay for themselves after a few times round.

## Make instructions short

Simple instructions between registers execute more quickly than they can be fetched. Fetching takes 2 clocks for each byte. So the shorter form wins:

| Instead of | Write | Saves |
|---|---|---|
| `MOVD 5, R0` | `MOVQD 5, R0` | 4 bytes, 8 clocks |
| `ADDD 4, R0` | `ADDQD 4, R0` | 4 bytes, 8 clocks |
| `MOVD 1000, R0` | `ADDR @1000, R0` | 2 bytes |
| `CMPD 0, R0` | `CMPQD 0, R0` | 4 bytes |
| `MULD 2, R0` | `ADDD R0, R0` | Over 80 clocks |

## Avoid branches

A branch that is taken throws away the instructions already fetched. It costs 17 clocks, as much as four simple instructions. One that isn't taken costs 7.

- **Let the usual case fall through.**
- **Unroll short loops.** Do the work two or four times for each {insn}`ACBi`.
- **Compute instead of branching,** with {insn}`Scondi`. [This page](branches.md) has an example.
- **Put one test at the bottom of a loop,** not one at the top and a branch at the bottom.

## Avoid multiplying and dividing

| | Clocks |
|---|---|
| {insn}`MULi`, double word | 87 |
| … word | 55 |
| {insn}`QUOi`, double word | 126 |
| A shift by *n* | 20 + *n* |
| `ADDD R0, R0` | 4 |
| `ADDR` with a scaled index | About 20 |

- **Multiply by small constants** with additions and {insn}`ADDR`. {insn}`MULi` has a table.
- **Double by adding.** For up to 6 places, adding is quicker than shifting.
- **Divide by a power of two** with a shift, if you know that the number isn't negative.
- **Use the shortest length that is enough.** Each byte less saves 16 clocks.

## Align data

A word or double word at an odd address takes another bus cycle, 4 clocks. `.align 2` in front of it is enough on an NS32016. Use `.align 4` if the program may run on an NS32032 or later, with a 32-bit bus.

The stack matters most. If SP is odd, every push and pop is slow. Push bytes as double words.

Instructions needn't be aligned. The start of a loop gains a little from an even address.

## Use the block instructions

Copying 16 bytes:

| | Clocks |
|---|---|
| `MOVMD`, 4 double words | 108 |
| Four `MOVD 0(R1), 0(R2)` | 110 or so |
| `MOVSD` | 157, and setting up |
| `MOVSB` | 377, and setting up |

For more than about 32 bytes, `MOVSD` wins: 29 clocks for each 4 bytes. `MOVSB` takes 84 for the same.

## Choose the right call

| | Clocks, with the return |
|---|---|
| {insn}`BSR` | 52 |
| {insn}`JSR` | 52 to 57 |
| {insn}`CXP` | 98 |
| {insn}`ENTER` and {insn}`EXIT`, without registers | 48 more |
| … for each register saved | 24 |

A small procedure can spend most of its time on this. Put its code where it is called, or have it use only registers that needn't be saved.

## Don't expect overlap

The processor doesn't fetch ahead usefully for long: the queue holds eight bytes, and empties at each branch. It doesn't work while the [FPU](../floating-point/speed.md) does either. So there is nothing to gain from mixing
slow and quick instructions in a clever order.

## An example

Adding up an array of double words, with its address in R1 and its length in R2:

```
slow:   MOVQD   0, R0
        MOVQD   0, R3
loop1:  CMPD    R3, R2          ; finished?
        BGE     done1
        ADDD    0(R1)[R3:D], R0
        ADDD    1, R3
        BR      loop1
done1:
```

That takes about 4 + 7 + 29 + 12 + 17 + 4, or 73 clocks for each element. A pointer and {insn}`ACBi` do better:

```
better: MOVQD   0, R0
loop2:  ADDD    0(R1), R0
        ADDQD   4, R1
        ACBD    -1, R2, loop2
```

Now it is 17 + 4 + 22, or 43. Doing four at a time spreads the cost of the branch:

```
fast:   MOVQD   0, R0
        LSHD    -2, R2          ; groups of four
loop4:  ADDD    0(R1), R0
        ADDD    4(R1), R0
        ADDD    8(R1), R0
        ADDD    12(R1), R0
        ADDD    16, R1
        ACBD    -1, R2, loop4
```

That is 4 × 17 + 12 + 22, or about 26 for each element. It only does complete groups, and at least one. These totals are from the [cost model](../timing/cost-model.md), not from a test {evidence}`modelled`.

## On other processors

The NS32032 fetches twice as fast, so short instructions matter less. The NS32532 has caches and overlaps its instructions: there, simple instructions in registers are still the quickest, but these figures don't apply.

## See also

[Cost model](../timing/cost-model.md), [Choosing addressing modes](choosing-modes.md), [Floating-point speed](../floating-point/speed.md), [Strings and blocks](strings.md)
