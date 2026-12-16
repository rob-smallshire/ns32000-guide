# Acorn and the ARM

Acorn was a customer for the NS32016, and then designed a processor that outlived everything in this guide. The first led to the second, partly by disappointment.

## Looking for something better

In about 1983 Acorn needed a successor to the 6502 of the BBC Micro, and tried the new 16-bit and 32-bit processors, by building second processors with them. Two designers have described what they found, in interviews in 2012:

**They were slow.** Sophie Wilson found that chips with twice the clock and twice the bus of a 6502 were often slower {src}`WILSON12 21`.

**They wasted memory.** Steve Furber gives two complaints about the 68000 and the 32016. They couldn't respond to interrupts as quickly as a 6502. And they couldn't use memory as fast as it could go, when memory was the main cost of a computer {src}`FURBER12 12`.

## The arithmetic

Wilson compares how much each can read {src}`WILSON12 21`. To this we have added the NS32016 that we measured {evidence}`inferred`:

| | Each bus cycle | Millions of bytes a second |
|---|---|---|
| 6502 at 4 MHz | 1 byte, 1 clock | 4 |
| 68000 at 8 MHz | 2 bytes, 4 clocks | 4 |
| NS32016 at 6 MHz | 2 bytes, 4 clocks | 3 |
| NS32016 at 10 MHz | 2 bytes, 4 clocks | 5 |
| What Acorn could build | | 16 to 32 |

**Our measurements agree with their conclusion.** An NS32016 running simple instructions is [limited by its bus](../timing/cost-model.md), and not by its arithmetic. `ADDD R1, R0` is an operation on 32 bits that takes 4 clocks, because
that's how long it takes to fetch the next two bytes.

The slow instructions are the rest of the story. {insn}`DIVD` takes about 90 clocks, and {insn}`MOVMi` and {insn}`ENTER` can take over 100. An interrupt waits for the end of most instructions, so a program can't rely on a quick answer.

## A visit to Israel

The Acorn people went to see National's designers, and found a large building with many people in it {src}`WILSON12 21`. Furber's conclusion was that processors needed big teams and a long time, and weren't for a company like theirs {src}`FURBER12 13`.

Then they visited the makers of the 6502's successor, and found a few people in bungalows {src}`WILSON12 21`. They had also read of simple processors designed by students at Berkeley and Stanford {src}`FURBER12 12`. That changed their minds.

Wilson says that they kept expecting to find out what made it so difficult for National, and never did {src}`WILSON12 22`.

## Two answers

| | NS32016 | ARM |
|---|---|---|
| Each instruction should | do as much as possible | take one clock if possible |
| Memory is | scarce, so code should be small | fast, so keep it busy |
| Work is done | anywhere | in registers |
| Written for | compilers, as imagined in 1980 | compilers, as they were, and people |

The first ARM worked on 26 April 1985, in a [second processor](../systems/acorn-32016.md) box on the Tube. At that time, Wilson recalls, the NS32016 was at revision J {src}`WILSON12 23`.

Acorn kept the NS32016 for work that needed large programs in standard languages: FORTRAN, Pascal and C, under [Panos](../systems/pandora.md#panos).

## See also

[Its rivals](rivals.md), [The cost model](../timing/cost-model.md), [Acorn's 32016 machines](../systems/acorn-32016.md)
