# Open questions

What we don't know yet, and which test would settle it.

## How `FFSi` behaves when the search starts part-way

We timed {insn}`FFSi` only with a starting offset of 0. Two cases would complete the picture:
- a search starting above bit 0: does the time depend on the bits searched, or on the bit's position?
- a base that isn't zero, but whose 1 bits all lie below the start: is it as quick as a base of zero?

## Whether `ADDR` keeps all 32 bits on the NS32016

`ADDR 0(R0)[R0:W], R0` is a quick way to [multiply by 3](../instructions/muli.md#multiplying-by-a-constant), if the
sum keeps its top byte on a processor with 24-bit addresses. A test would multiply a number above 2²⁴.

## Instructions we haven't timed

Among those whose pages are written:

- arithmetic: `ADDQi`, `ADDCi`, `SUBi`, `SUBCi`, `NEGi`, `ABSi`
- logic: `ORi`, `XORi`, `BICi`, `COMi`, `NOTi`, `Scondi`
- others: `CMPQi`, `MOVXBW`, `MOVZBW`

Their pages give National's figures.

:::{admonition} Not written yet
:class: note
Planned for this section:

- Behaviour still unexplained
- Timings not yet measured
- Documents we are looking for
:::
