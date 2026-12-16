# Glossary

:::{glossary}
abort
  What an MMU does to stop a memory access that isn't allowed, or whose page isn't in memory. See [Aborts](../memory-management/aborts.md).

access class
  What an instruction does with an operand: reads it, writes it, reads then writes it, or uses
  only its address. See [Access classes](../addressing-modes/access-classes.md).

addressing mode
  A way of saying where an operand is. See [Addressing modes](../addressing-modes/index.md).

basic instruction
  The first one to three bytes of an instruction, holding the opcode and the addressing modes.

bus cycle
  One transfer on the NS32016's bus, of one or two bytes. It takes four clocks without wait
  states.

CFG
  The configuration register, which says what is attached to the processor. See [Registers](../architecture/registers.md#configuration).

clock
  One cycle of the processor's clock, the unit for every time in this guide. At 6 MHz it lasts
  167 nanoseconds.

CMOS
  A way of making chips that need little power. The first NS32000 chips used an older one, NMOS, which National called XMOS.

displacement
  A signed number stored in an instruction in one, two or four bytes, and usually added to a
  register to form an address. See [Displacements](../encoding/displacements.md).

double word
  32 bits. A word is 16.

effective address
  The address that an addressing mode works out for an operand.

errata
  A maker's list of the faults in a chip. See [Revisions and errata](../chips/errata.md).

family
  Here, the instructions that differ only in the length of their operands, such as `ADDB`, `ADDW` and `ADDD`. It is written with a letter in italics for the length, as ADD*i*.

format
  One of the 20 ways in which an instruction's first bytes are laid out. See [Formats](../encoding/formats.md).

FPU
  Floating-point unit. For the NS32016, usually the NS32081.

frame
  The part of the stack that belongs to one call of a procedure. The FP register points to it. See [Writing procedures](../guide/procedures.md).

FSR
  Floating-Point Status Register, which selects rounding and traps and records exceptions.

ICU
  Interrupt Control Unit, the NS32202. See [Support chips](../chips/support-chips.md).

instruction queue
  Eight bytes inside the NS32016 that hold instructions fetched ahead of time.

link table
  A module's list of the things it uses from other modules. See [Modules](../architecture/modules.md).

MMU
  Memory Management Unit, which translates addresses. For the NS32016, the NS32082. See [Memory management](../memory-management/index.md).

module
  A part of a program with its own code, static variables and link table. See [Modules](../architecture/modules.md).

page
  A block of memory that an MMU can move or protect: 512 bytes with an NS32082.

Pandora
  The firmware of Acorn's 32016 machines. See [Pandora and Panos](../systems/pandora.md).

privileged
  Allowed only in supervisor mode. Elsewhere such an instruction causes {trap}`ILL`.

procedure descriptor
  Four bytes that say where a procedure in another module is. See [Modules](../architecture/modules.md#the-pieces).

PSR
  [Processor Status Register](../architecture/processor-status-register.md).

refill
  Fetching instructions again after a branch, when the {term}`instruction queue` has been emptied. See the [cost model](../timing/cost-model.md).

refresh
  The regular accesses that keep dynamic memory from losing its contents. It belongs to the
  board, not the processor, and takes time from the bus.

revision
  A version of a chip, marked by a letter. Later ones mend faults in earlier ones.

scale factor
  The 1, 2, 4 or 8 by which an index is multiplied. See [Scaled index](../addressing-modes/scaled-index.md).

slave processor
  A chip that carries out some instructions for the processor, such as the {term}`FPU` and {term}`MMU`.

supervisor mode
  The state in which everything is allowed, for an operating system. Programs run in user mode. See [PSR](../architecture/processor-status-register.md).

TCU
  Timing Control Unit, the NS32201. It makes the clock.

trap
  A call to the operating system, made by the processor when an instruction can't go on or asks for it. See [Traps and interrupts](../architecture/traps.md).

Tube
  Acorn's link between a BBC Micro and a second processor. See [The Tube](../systems/tube.md).

UPSR
  The low byte of the {term}`PSR`, which any program may change.

wait state
  An extra clock added to a {term}`bus cycle` for slow memory. See [Adapting to a board](../timing/boards.md).
:::
