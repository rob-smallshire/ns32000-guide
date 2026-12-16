# Debugging

The NS32082 watches every address on its way to memory, so it can also stop a program when it uses a particular one. Replacing an instruction with {insn}`BPT` works only for instructions, and only in
RAM. This works for data and for ROM too.

## Breakpoint registers

There are two, `BPR0` and `BPR1` {src}`DB86 pdf 500`:

```{bit-fields} A breakpoint register, high byte
AS | 1 | operand0
VP | 1 | operand0
BE | 1 | operand1
BR | 1 | operand1
BW | 1 | operand1
CE | 1 | operand2
reserved | 2 | reserved
```

Bits 0 to 23 are the address.

| Field | Bit | Meaning |
|---|---|---|
| CE | 26 | Use the counter. `BPR0` only |
| BW | 27 | Break when the address is written |
| BR | 28 | Break when it is read as data |
| BE | 29 | Break before the instruction at the address runs |
| VP | 30 | The address is virtual (0) or physical (1) |
| AS | 31 | Which map, for a virtual address; or bit 24 of a physical one |

With all the conditions clear, the register is off.

Hunter's manual has VP the other way round {src}`PRM 2-15`. We follow National's databook, which is fuller and consistent with itself.

## Turning them on

Set `BEN` in the [MSR](registers.md#msr). Set `UB` as well to ignore what the operating system does.

`AI` chooses how the program is stopped. If it is 0, the MMU interrupts. If it is 1, the instruction aborts, so it is stopped before it has done anything.

To start a program with breakpoints on, load the MSR and return to it with `RETT`, with interrupts off. The MMU waits for two jumps before it begins to look, and so it doesn't catch the debugger itself
{src}`DB86 pdf 503`.

## Passing a breakpoint several times

`BCNT` holds a count. With `CE` set in `BPR0`, each time that the conditions are met the count goes down by one, and the program is stopped only when it is zero. That helps to reach the 500th time
round a loop.

## Limits

- Breaking on execution works only on a processor with a 16-bit bus.
- The address must be that of an instruction's first byte.
- An access that only touches the address with its later bytes may not be noticed. Watch the address that the instruction uses.

## On later processors

The NS32382 has one breakpoint, with a mask, so that it can watch a range {src}`PRM 2-18`.

The NS32532 does it without the MMU. Its registers `DCR`, `DSR`, `CAR` and `BPC` belong to the processor, and it traps through a vector of its own, DBG. Use {insn}`LPRi` and {insn}`SPRi`.

## See also

{insn}`BPT`, {insn}`DIA`, [Tracing](../architecture/traps.md#tracing), [MMU registers](registers.md), {insn}`LMR`
