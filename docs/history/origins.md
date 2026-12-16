# Origins

In 2008 the Computer History Museum brought together five people who had made and sold the Series 32000. Most of this page is their account {src}`CHM08`. They were speaking some 25 years later, and from National's side.

## A VAX on a chip

Around 1979 and 1980 National wanted to be in workstations, and a workstation needed a processor. The machine that everyone admired was Digital's VAX {src}`CHM08 3`. Pierre Lamond,
National's head of technology, wanted the best architecture in the world, and there was a group of able engineers in Israel to design it {src}`CHM08 4`.

The result looks like a VAX in many ways: general operands, instructions for procedures, strings, and bit fields, and memory in pages. It isn't compatible with one.

Some accounts go further, and say that it *began* as a true single-chip VAX, until Digital sued {src}`WIKIPEDIA`. The five don't mention this, though one calls the architecture "borrowed" {src}`CHM08 4`.

It was also meant for compilers. Its first architects thought in Pascal, which explains [modules](../architecture/modules.md), {insn}`CHECKi` and {insn}`INDEXi`. Then the world chose C {src}`CHM08 18`.

## Five chips at once

Most companies were struggling with one 32-bit processor. National set out to make a processor, an FPU, an MMU, an interrupt controller and a clock, all together, that would run Unix {src}`CHM08 21`:

- The manufacturing process didn't exist in the company.
- The first chips were drawn by hand on plastic film {src}`CHM08 20`.
- Design was in Tel Aviv and marketing in Santa Clara, ten hours apart.

It took many attempts. They used up the letters of the alphabet for revisions, and went on to another {src}`CHM08 4`. See [Revisions and errata](../chips/errata.md) for what that meant to users.

Customers kept asking for the 10 MHz version that had been promised {src}`CHM08 8`. The team learned. Their last processor for general use, the NS32532, ran Unix on its first silicon {src}`CHM08 10`.

## Why it didn't win

The five agree that the architecture wasn't the reason:

- **It was late.** By the time that it worked well, Intel was in the PC {src}`CHM08 10`.
- **National could afford to fail.** It had other products. Intel, which had lost the memory business, hadn't {src}`CHM08 9`.
- **Choosing a processor is choosing a company.** National's salespeople sold components to engineers. Intel's went to the chairman {src}`CHM08 22`. The computer maker Burroughs spent two years moving to the Series 32000, and then went back {src}`CHM08 15`.
- **Software.** By the end, customers wanted whatever ran the programs that they had {src}`CHM08 23`.

There were also simpler machines on the way. National's own compiler writers couldn't find a use for much of what the chip could do {src}`CHM08 19`. Others drew [a conclusion from that](acorn-and-arm.md).

## What became of it

From about 1987 National sold the design as [embedded processors](../chips/embedded-processors.md), for printers and fax machines.

A last processor, called Swordfish, could start more than one instruction at a time. It came too late to compete, and the family ended in the 1990s {src}`WIKIPEDIA`.

Its people did well. The panel counts among them the leaders of Intel's Pentium and of its MMX instructions, and the founders of several companies {src}`CHM08 2, 26`.

## See also

[The family, year by year](family.md), [Its rivals](rivals.md)
