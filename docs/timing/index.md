# Timing

How long instructions take, and why.

| Page | Subject |
|---|---|
| [Cost model](cost-model.md) | Work out the time of any instruction sequence by hand |
| [All the measurements](measurements.md) | Some 1,000 cases, by instruction |
| [The full model](full-model.md) | Clock by clock, for a program to follow |
| [Adapting to a board](boards.md) | Wait states, refresh, an MMU and clock speed |
| [Chip revisions](revisions.md) | What an NS32016 Rev. R and an NS32081 Rev. E do differently |

For advice rather than figures, see [Writing fast code](../guide/fast-code.md).

National's manual lists times for every instruction, but leaves out the time taken to fetch them
{src}`ISR B-1`. So we measured some 3,000 loops on real hardware {src}`PROBE`, and built models from
the results.

## Reading the timing tables

Each instruction's page has a table of times. They are in {term}`clocks <clock>`, for one instruction in a long
run of the same instruction, and give three figures:

Chip alone {evidence}`modelled`
: What our full timing model gives for an NS32016 with no wait states, no MMU and no memory {term}`refresh`.
  Start from this one.

On the test board {evidence}`measured`
: What we measured, on one NS32016 Rev. K and one NS32081 Rev. D. That board's refresh adds up to about 4%. A few
  instructions take longer on later revisions: see [Chip revisions](revisions.md).

National's estimate {evidence}`documented`
: What the formulas in {src}`ISR B-1 to B-12` give, with no MMU.

Fractions appear because the figures are averages over many repetitions.

```{toctree}
:hidden:
cost-model
measurements
full-model
boards
revisions
```
