# Glossary

:::{glossary}
access class
  What an instruction does with an operand: reads it, writes it, reads then writes it, or uses
  only its address. See [Access classes](../addressing-modes/access-classes.md).

basic instruction
  The first one to three bytes of an instruction, holding the opcode and the addressing modes.

bus cycle
  One transfer on the NS32016's bus, of one or two bytes. It takes four clocks without wait
  states.

clock
  One cycle of the processor's clock, the unit for every time in this guide. At 6 MHz it lasts
  167 nanoseconds.

displacement
  A signed number stored in an instruction in one, two or four bytes, and usually added to a
  register to form an address. See [Displacements](../encoding/displacements.md).

double word
  32 bits. A word is 16.

effective address
  The address that an addressing mode works out for an operand.

FPU
  Floating-point unit. For the NS32016, usually the NS32081.

FSR
  Floating-Point Status Register, which selects rounding and traps and records exceptions.

instruction queue
  Eight bytes inside the NS32016 that hold instructions fetched ahead of time.

PSR
  [Processor Status Register](../architecture/processor-status-register.md).

refresh
  The regular accesses that keep dynamic memory from losing its contents. It belongs to the
  board, not the processor, and takes time from the bus.

UPSR
  The low byte of the {term}`PSR`, which any program may change.
:::
