# Open questions

What we don't know yet, and which test would settle it.

## How `FFSi` behaves when the search starts part-way

We timed {insn}`FFSi` only with a starting offset of 0. Two cases would complete the picture:
- a search starting above bit 0: does the time depend on the bits searched, or on the bit's position?
- a base that isn't zero, but whose 1 bits all lie below the start: is it as quick as a base of zero?

:::{admonition} Not written yet
:class: note
Planned for this section:

- Behaviour still unexplained
- Timings not yet measured
- Documents we are looking for
:::
