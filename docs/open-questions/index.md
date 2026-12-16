# Open questions

What we don't know yet, and what would settle it. If you can help, please do.

## Behaviour

For any NS32016:

| Question | Where it matters |
|---|---|
| What does a shift give if the count is as long as the operand, or longer? | {insn}`ASHi`, {insn}`LSHi`, {insn}`ROTi` |
| What does {insn}`DEIi` leave if the quotient doesn't fit? | [Dividing integers](../guide/integer-division.md) |
| What is the most negative number divided by −1? | [Dividing integers](../guide/integer-division.md) |
| Does division by zero leave everything as it was? National says so | {insn}`DIVi` |
| Does {insn}`ADDR` keep all 32 bits of its sum, when addresses have 24? | [Multiplying by a constant](../instructions/muli.md#multiplying-by-a-constant) |
| What happens if a constant is the *destination*? | [Immediate mode](../addressing-modes/immediate.md) |
| Do undefined operations trap inside formats that are otherwise valid? Whole formats do | [Undefined encodings](../encoding/undefined.md) |
| What does {insn}`MEIi` do with R3, R5 and R7? With R1 it uses R0 for the rest | {insn}`MEIi` |
| Do addresses above 24 bits wrap round for data, as they do for branches? | [Memory space](../addressing-modes/memory-space.md) |

For an NS32081:

| Question | Where it matters |
|---|---|
| What does double precision do with an odd register? It doesn't trap | [FPU registers](../floating-point/registers.md) |

## Times that surprise us

- **`ADDF` to memory** takes 5 to 7 clocks more than we expect.
- **`DIVF` and `DIVL`** have a step of 6 clocks that depends on the numbers, and we haven't found the rule.
- **{insn}`FFSi`:** does the time depend on how many bits are searched, or on where the 1 is? We always started at 0.

## Instructions that we haven't timed

Their pages give National's figures:

| Group | Instructions |
|---|---|
| Arithmetic | {insn}`ADDQi` {insn}`ADDCi` {insn}`SUBi` {insn}`SUBCi` {insn}`NEGi` {insn}`ABSi` |
| Logic | {insn}`ORi` {insn}`XORi` {insn}`BICi` {insn}`COMi` {insn}`NOTi` {insn}`Scondi` {insn}`CBITIi` |
| Moves | {insn}`CMPQi` {insn}`MOVXBW` {insn}`MOVZBW` |
| Translated strings | {insn}`CMPST` {insn}`SKPST` |
| System | {insn}`SVC` {insn}`BPT` {insn}`FLAG` {insn}`RETT` {insn}`RETI` {insn}`LPRi` {insn}`SPRi` {insn}`ADJSPi` {insn}`BISPSRi` {insn}`CXPD` {insn}`CVTP` |

Many of the others have been timed only with registers, or only with one kind of memory operand. [All the measurements](../timing/measurements.md) shows which.

## Hardware that we haven't tried

- **Other revisions** of the NS32016 and NS32081. Ours are K and D.
- **An NS32082 MMU.** Everything under [Memory management](../memory-management/index.md) is from manuals.
- **Any other processor:** NS32032, NS32332, NS32532, and the embedded ones. The NS32032 would be the most interesting, as it would show what the bus costs.

## Where documents disagree

- **Breakpoints in the NS32082.** Hunter's manual and National's 1986 databook exchange the meaning of two bits. See [Debugging](../memory-management/debugging.md).
- **{insn}`SBITPS`.** National's example sets five bits and shows six.
- **`FFSi`.** National's times don't fit ours: see [its page](../instructions/ffsi.md).
- **Displacements.** National first limited the longest to 24 bits, then allowed 30. See [Displacements](../encoding/displacements.md).

## Documents that we would like to see

- The manuals of National's later **GNX** assembler and compilers
- The **monitor manual** for National's development boards
- Sheets like [National's of August 1985](../chips/errata.md) for any other revision
- National's **benchmark report** of August 1983
- Any account of **format 15**'s unexplained bit. See [Custom slaves](../encoding/custom-slaves.md)
- Manuals for **Panos**
