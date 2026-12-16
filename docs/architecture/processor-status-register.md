# Processor Status Register

The PSR holds the results of comparisons and arithmetic, and the processor's operating modes. Its
low byte, the **UPSR**, is open to any program. The high byte belongs to the supervisor: touching it
from user mode causes Trap (ILL) {src}`ISR 2-6`.

```{bit-fields} Processor Status Register
 | 4 | reserved
I | 1 | operand0
P | 1 | operand0
S | 1 | operand0
U | 1 | operand0
N | 1 | operand1
Z | 1 | operand1
F | 1 | operand1
 | 2 | reserved
L | 1 | operand1
T | 1 | operand1
C | 1 | operand1
```

## The flags any program can use

{anchor}`flag-c`C, carry
: Set by a carry out of an addition, or a borrow in a subtraction.

{anchor}`flag-t`T, trace
: While set, Trap (TRC) follows every instruction, for single-stepping.

{anchor}`flag-l`L, low
: The result of an *unsigned* comparison.

{anchor}`flag-f`F, flag
: A general-purpose flag. Addition and subtraction set it on signed overflow, and string and bit
  instructions use it to report what they found.

{anchor}`flag-z`Z, zero
: Set when a comparison finds its operands equal.

{anchor}`flag-n`N, negative
: The result of a *signed* comparison.

See {src}`ISR 2-7, 2-8` for the formal definitions.

## The supervisor's flags

{anchor}`flag-u`U, user
: 1 in user mode, 0 in supervisor mode.

{anchor}`flag-s`S, stack
: Chooses the stack pointer: 0 for the interrupt stack (SP0), 1 for the user stack (SP1).

{anchor}`flag-p`P, trace pending
: Works with T, so that each instruction is traced once even when an interrupt intervenes.

{anchor}`flag-i`I, interrupt
: Enables maskable interrupts.

The NS32532, NS32GX32 and NS32GX320 add {anchor}`flag-v`**V**, in bit 4, which makes integer overflow cause a trap
{src}`32532DS pdf 39`.

## Two surprises

### Arithmetic doesn't set Z or N

On most processors of the time you could add, then branch on zero. Here {insn}`ADDi` changes only C
and F, and {insn}`MOVi` changes nothing. To test a result, compare it:

```
        ADDD    R1, R0
        CMPQD   0, R0           ; Z is set if the sum is zero
        BEQ     empty
```

The reward is that you can put moves between a comparison and its branch.

### Comparisons read left to right

The flags describe the *second* operand against the first: N and L are set when the second is
**less** {src}`ISR 2-7, 2-8`. The branch names are chosen so that the source still reads naturally.
After `CMPD R0, R1`, `BGT` branches if R0 is greater than R1.

| Branch if the first operand is | Signed | Unsigned | True when |
|---|---|---|---|
| equal | `BEQ` | `BEQ` | Z = 1 |
| not equal | `BNE` | `BNE` | Z = 0 |
| greater | `BGT` | `BHI` | N = 1, or L = 1 |
| less or equal | `BLE` | `BLS` | N = 0, or L = 0 |
| less | `BLT` | `BLO` | Z = 0 and N = 0, or Z = 0 and L = 0 |
| greater or equal | `BGE` | `BHS` | Z = 1 or N = 1, or Z = 1 or L = 1 |

So N doesn't have its usual meaning, the sign of a result. Read that way, every signed branch looks
backwards.

## Changing it

{insn}`BISPSRi` sets bits and {insn}`BICPSRi` clears them. {insn}`LPRi` and {insn}`SPRi` load and
store the whole register, or just `UPSR`. Leave the reserved bits alone: some later processors use them.
