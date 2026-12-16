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
ADDi | `ADD`, `SUB` and similar, with a source in memory
ADDi.register | … with a source in a register, or a constant
ADDi.memory | … to memory
ANDi | `AND`
CMPi | `CMP`
MOVi | `MOV` from memory to a register
MOVi.register | `MOV` from a register or constant
MOVi.memory | `MOV` to memory
MOVQi | `MOVQ`
MOVXiD | `MOVX`
MOVZiD | `MOVZ`
register_to_memory | Any of these from a register to memory, as well
```

```{model-clocks}
multiply.byte | Multiplying and dividing: for each byte of the length
MULi | … and for `MUL`
MEIi | … `MEI`
DEIi | … `DEI`
INDEXi | … `INDEX`
QUOi.++ | … `QUO`, both positive
REMi.++ | … `REM`, both positive
DIVi.++.inexact | … `DIV`, both positive, with a remainder
MODi.++.inexact | … `MOD`, the same
long.memory_source | All these and shifts, if the source is in memory
```

{insn}`DIVi` has the figures for other signs.

```{model-clocks}
shift.base | A shift
shift.some | … unless the count is a multiple of 32
shift.bit | … for each bit
FFSi.found | `FFS`, if there is a 1
FFSi.bit | … for each bit before it
FFSi.none | `FFS`, if there isn't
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

We only timed these in pairs, so the split between a pair is a guess.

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

The operations depend on the numbers. [Floating-point speed](../floating-point/speed.md) explains how.

## Refresh

On our test board, a counter of 64 clocks asks for a refresh. It must wait until the bus is between cycles, and then it holds the bus. This repeats every 71 clocks if the bus is busy {evidence}`measured`. [Adapting to a
board](boards.md) says what to change for another.

## How accurate it is

```{cost-accuracy}
```

These are the same measurements that it was fitted to. When we left some out, and fitted the rest, the average error on those left out was 0.7 to 1.0%.

Some things it doesn't explain:

- A step of 6 clocks in {insn}`DIVf`, for some values
- 5 to 7 extra clocks for {insn}`ADDf` to memory
- Anything that we didn't measure. It refuses those

## Getting it

It is written in Python, without other libraries, in our `ns32k-probe` project. It takes a description of each instruction as it is executed, so an emulator can drive it. [Emulation](../emulation/timing.md) explains.

## See also

[Cost model](cost-model.md), [All the measurements](measurements.md), [Adapting to a board](boards.md)
