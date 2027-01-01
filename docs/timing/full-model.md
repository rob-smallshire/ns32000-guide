# The full model

This model follows the processor clock by clock. It agrees with our measurements to within 1% on average, and takes a program to run. The [cost model](cost-model.md) is a simpler version to use by hand.

We fitted it to the measurements {evidence}`modelled`. It isn't a description of the circuits. When a total is split between two steps, only the total is known.

## The parts

There are two clocks. The *execution unit* has its own time, and so does the *bus*. Each waits for the other only when it needs something.

### The bus

A bus cycle takes 4 clocks, plus any wait states. It moves two bytes at an even address, or one.

The *queue* holds up to 8 bytes of instructions. Whenever the bus is free and the queue has room for two bytes, the bus fetches the next two. At an odd address it fetches one.

A request for data from the execution unit goes first. But it must wait for a cycle that has already begun.

### Taking instruction bytes

The execution unit takes the basic instruction and its index bytes from the queue together. It takes each displacement or constant when it comes to it. If the bytes aren't there yet, it waits.

If the queue was full, the next fetch can start only when bytes have been taken.

### A branch

The queue is emptied, and fetching starts again at the target. If a fetch is under way, it has to finish first. That is why the times of branches go up in steps of four.

## An ordinary instruction

In order:

1. Take the basic instruction.
2. Decode it.
3. For each operand, take its displacements and work out the address. If it is read, read it.
4. Take any other operand.
5. Do the operation.
6. Write the result.

```{model-clocks}
decode | Decoding
address | An address from one displacement
displacement.4 | … more if it has four bytes
immediate | A constant
immediate + immediate.4 | A constant of four bytes
tos.read | `TOS` as a source
tos.write | `TOS` as a destination
pointer | After reading each pointer, for memory relative and external
pointer.displacement | Adding the second displacement to it
index + index.1 | Scaled index by `B`
index + index.2 | … by `W`
index + index.4 | … by `D`
index + index.8 | … by `Q`
```

**Reading** lets the execution unit go on one clock before the last bus cycle ends. **Writing** does too: the execution unit can start the next instruction. Both are National's rules {src}`ISR B-1`.

## Operations

```{model-clocks}
ADDi.register | `ADD` and the seven that match it, between registers
ADDi | … from memory to a register
ADDi.store | … from a register to memory
ADDi.memory | … from memory to memory
CMPi | `CMP`, with the first operand in memory
MOVi.register | `MOV` between registers
MOVi | … from memory to a register
MOVi.memory | … to memory
MOVQi | `MOVQ` to a register
MOVXiD | `MOVX` from memory
MOVZiD | `MOVZ` from memory
register_to_memory | Any instruction from a register to memory, as well, unless it has a figure of its own
```

```{model-clocks}
multiply.byte | Multiplying and dividing: for each byte of the length
MULi | … and for `MUL`
MEIi | … `MEI`
DEIi | … `DEI`
QUOi.++ | … `QUO`, both positive
REMi.++ | … `REM`, both positive
DIVi.++.inexact | … `DIV`, both positive, with a remainder
MODi.++.inexact | … `MOD`, the same
long.memory_source | `MUL`, these four and shifts, if the source is in memory
long.after_short | All of these, shifts and `FFS`, after an instruction that isn't one
```

{insn}`DIVi` has the figures for other signs. `INDEX` takes the same time at any length. An instruction's own page has the figures for operands in memory.

```{model-clocks}
shift.base | A shift
shift.some | … unless the count is a multiple of 32
shift.bit | … for each bit
shift.right | … if it goes right
FFSi.found | `FFS`, if there is a 1
FFSi.bit | … for each bit before it
FFSi.none | `FFS`, if there isn't
FFSi.start | … if it doesn't start at bit 0. Add 1 more for each bit skipped
bit.test | `TBIT` in a register
bit.set | `SBIT` or `CBIT` in a register
bit.invert | `IBIT` in a register
bit.memory | Any of these in memory, before reading the byte
EXTi.base | `EXT`
INSi.base | `INS`
EXTSi.base | `EXTS`
INSSi.base | `INSS`
```

## Branches and calls

```{model-clocks}
branch.decode | Decoding a branch
branch.taken | … if it is taken
branch.not_taken | … if not
ACBi.decode | Decoding `ACB`
ACBi.taken | … if it branches
ACBi.not_taken | … if not
JUMP.before | `JUMP` and `JSR`, after the address
BSR.before | `BSR`, before pushing
RET.before + RET.after | `RET`
CXP.before | `CXP`
RXP.before | `RXP`
CASEi.before | `CASE`
module.access | `CXP` and `RXP`, for each access to memory
```

```{model-clocks}
SAVE.base | `SAVE`
SAVE.some | … if there are any registers
ENTER.base | `ENTER`
ENTER.some | … if there are any registers
registers.write | … for each register pushed, besides the bus
registers.read | `RESTORE` and `EXIT`, for each register, besides the bus
```

We timed these in pairs and one at a time.

## Strings and blocks

Each element is read, and then compared or written. The pages of {insn}`MOVSi`, {insn}`CMPSi`, {insn}`SKPSi`, {insn}`MOVMi` and {insn}`CMPMi` have totals for each element.

## Floating point

The processor does nothing else until the FPU has finished. Each operand in memory costs its bus cycles, and then the time to pass it on:

```{model-clocks}
slave.load | Loading a single-precision operand
slave.load + slave.load.more | Loading a double-precision operand
slave.store + slave.store.more | Storing a double-precision result
slave.store | Storing a single-precision result
```

The operations depend on the numbers. [Floating-point speed](../floating-point/speed.md) explains how. {insn}`DIVf` depends on every bit, so the model follows its [divider](../instructions/divf.md#the-correction) step by step.

## Refresh

On our test board, a counter of 64 clocks asks for a refresh. It must wait until the bus is between cycles, and then it holds the bus. This repeats every 71 clocks if the bus is busy {evidence}`measured`. [Adapting to a
board](boards.md) says what to change for another.

## How accurate it is

```{cost-accuracy}
```

These are the same measurements that it was fitted to. When we left some out, and fitted the rest, the average error on those left out was 0.7% in one trial and 0.9% in another. That was before we found the exact rule for {insn}`DIVf`.

(on-someone-elses-chip)=
### On someone else's chip

In 1985 National timed a loop of 30 instructions between registers, 256 times round, on an NS32016 at 10 MHz without wait states. It did so with and without an MMU, and published the loop {src}`AN464 2-4`. The model has never been fitted to those times. In microseconds:

| Length | National, without an MMU | Model | National, with one | Model |
|---|---|---|---|---|
| Byte | 12,668 | 12,845 | 12,750 | 12,897 |
| Word | 13,350 | 13,669 | 13,432 | 13,721 |
| Double word | 14,992 | 15,309 | 15,075 | 15,362 |

So it is 1 to 2% too high each time {evidence}`modelled`. That is worse than on our own chip, and always in the same direction. The revision of National's chip isn't stated. On the Rev. R that we timed, instructions between registers take exactly as long as on our Rev. K, so the revision is not an obvious reason {evidence}`measured`.

### On another revision

On a second board, at 10 MHz, with an NS32016 Rev. R and an NS32081 Rev. E, the model's mean error was 2.0% with the
clocks fitted to our Rev. K. A few instructions are slower on those chips (see [Chip revisions](revisions.md)). The
model takes the revisions as a parameter: a table of changes to its clocks for each NS32016, and one for each pair of
NS32016 and NS32081. With the changes fitted to that board, its mean error there is 0.7%. When we left out a quarter of
the loops and fitted the rest, it was 0.7% on those left out too {evidence}`modelled`.

### What it doesn't explain


- 5 to 7 extra clocks for {insn}`ADDf` to memory
- 4 clocks that a [loop over an array](cost-model.md#examples) saves at an even address
- Anything that we didn't measure. It refuses those

## Is there a pipeline?

The manuals say that the processor overlaps its work. One instruction is decoded while the last is executed {src}`PRM 1-11`, and a result is written to memory while the next instruction begins {src}`ISR B-1`. This model has no such stages, only a queue. Does it matter?

We tried adding them, and fitted each version to the same loops. The errors are averages, before rounding the clocks to whole numbers, and before the exact rule for {insn}`DIVf`:

| Version | Error |
|---|---|
| As above | 0.59% |
| … with decoding as a stage of its own | 0.59% |
| … and writing as well | 1.06% |

**Decoding in parallel fits, but explains nothing more.** It would take 3 clocks for a short opcode and 5 for a long one. All that shows is the clock that a long instruction loses after a short one, which the model has as a rule.

**Writing in parallel doesn't fit.** A double word written takes 4 clocks more than a byte, the whole of another bus cycle. If the next instruction could hide it, some would be missing {evidence}`measured`.

So the chip may well be built as they say, but a program can hardly tell {evidence}`inferred`.

## Getting it

It is written in Python, without other libraries, in our [ns32k-probe](https://github.com/rob-smallshire/ns32k-probe) project. It takes a description of each instruction as it is executed, so an emulator can drive it. [Emulation](../emulation/timing.md) explains.

## See also

[Cost model](cost-model.md), [All the measurements](measurements.md), [Adapting to a board](boards.md)
