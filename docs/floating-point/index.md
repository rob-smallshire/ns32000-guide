# Floating point

A separate chip does floating-point arithmetic: the NS32081, or a later *floating-point unit* (FPU). To a program, it looks like part of the processor. It adds instructions and
eight registers, and its operands use the same addressing modes as any others.

Behind the scenes, the processor fetches the operands, passes them to the FPU and waits.

| | Page |
|---|---|
| What numbers look like in memory, and which are refused | [Numbers](numbers.md) |
| F0 to F7, the status register and rounding | [Registers and status](registers.md) |
| What can go wrong, and what happens then | [Exceptions](exceptions.md) |
| How long everything takes | [Speed](speed.md) |
| NS32081, NS32381, NS32580 and NS32181 | [Differences between FPUs](fpus.md) |
| How to write programs | [Floating-point programs](../guide/floating-point.md) |

## The instructions

| | |
|---|---|
| Arithmetic | {insn}`ADDf` {insn}`SUBf` {insn}`MULf` {insn}`DIVf` {insn}`NEGf` {insn}`ABSf` |
| Comparing | {insn}`CMPf` |
| Moving | {insn}`MOVf` |
| Between precisions | {insn}`MOVFL` {insn}`MOVLF` |
| From integers | {insn}`MOVif` |
| To integers | {insn}`ROUNDfi` {insn}`TRUNCfi` {insn}`FLOORfi` |
| Status | {insn}`LFSR` {insn}`SFSR` |
| NS32381 and NS32181 only | {insn}`DOTf` {insn}`POLYf` {insn}`SCALBf` {insn}`LOGBf` |
| NS32580 only | {insn}`MACf` {insn}`SQRTf` |

There are no instructions for sines, logarithms or powers on any of them.

## Is there an FPU?

The F bit in [CFG](../architecture/registers.md#configuration) says whether floating-point instructions go to an FPU. An operating system sets it with {insn}`SETCFG`. If it is clear,
they trap as undefined, and the system may emulate them.

A program can't find out directly. It can ask the operating system, or try an instruction and see whether it traps.

```{toctree}
:hidden:

numbers
registers
exceptions
speed
fpus
```
