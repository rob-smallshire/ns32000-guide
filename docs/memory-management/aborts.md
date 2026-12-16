# Aborts

If the MMU can't allow an access, it stops the instruction. The processor takes the trap {trap}`ABT`, through vector 2.

There are three reasons:

- The level 1 entry isn't valid.
- The level 2 entry isn't valid.
- The [protection level](protection.md) forbids it.

## The instruction can run again

The processor puts back SP and the flags, if the instruction had changed them, and pushes the address of the instruction. So when the handler returns with {insn}`RETT`, the
instruction runs again from the beginning {src}`ISR 6-2`.

The [string instructions](../guide/strings.md) keep their place in R0, R1 and
R2, and carry on from there.

National was proud of this. The first 68000 couldn't restart an instruction, and the 68010 had to save 26 words of its internal state to do it {src}`DPVM84 pdf 8`.

## Finding the cause

| | NS32082 | NS32382 and NS32532 |
|---|---|---|
| The address that failed | `EIA` | `TEAR` |
| The reason | `TET`, bits 3 to 5 of the MSR | `TEX`, bits 0 to 1 of the MSR |
| Reading or writing | `ED`, bit 8. 1 means reading | `DDT`, bit 2. 1 means writing |

Read them with {insn}`SMR`. Note that the last is the other way round. The [registers](registers.md) page has the rest.

On an NS32082, clear the status afterwards, by writing 1 to bit 1 of the MSR.

## Virtual memory

Aborts let programs use more memory than there is. The operating system keeps some pages on disc, and marks them as invalid in the tables. When a program touches one:

1. The instruction aborts.
2. The handler finds a page of memory that it can reuse. If that page has been modified, it is first written to disc.
3. It reads the page that is wanted from disc.
4. It corrects the two table entries, and writes the old page's address to `EIA` so that the MMU forgets it.
5. It returns, and the instruction runs again.

The program notices nothing, except the time.

**Choosing a page to reuse.** The MMU sets the R bit in an entry whenever the page is used. The operating system clears them all from time to time. Those that are still clear later haven't been used lately.
The M bit says whether the copy on disc is out of date.

## What must stay in memory

A trap pushes its state, and reads a descriptor, before any handler can run. If that aborted too, nothing could deal with it. So these must always be present, as supervisor mode sees them
{src}`ISR 2-20, 2-22, 2-24`:

- The interrupt stack
- The dispatch table and any cascade table
- The module descriptors of trap and interrupt handlers
- The first page of each handler
- Addresses H'FFFE00 and H'FFFF00, which interrupts read

## See also

[Traps and interrupts](../architecture/traps.md), {insn}`RETT`, {insn}`SMR`, [Address translation](translation.md)
