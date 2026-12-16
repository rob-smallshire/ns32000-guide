# Recognising compiled code

Compilers have habits. If you know them, a disassembly becomes far easier to read.

## The shape of a procedure

```
max:    ENTER   [R4], 8         ; keep R4, and make 8 bytes of locals
        MOVD    8(FP), R0       ; the first argument
        MOVD    12(FP), R4      ; the second
        CMPD    R0, R4
        BGE     done
        MOVD    R4, R0
done:   EXIT    [R4]
        RET     0
```

- **{insn}`ENTER` and {insn}`EXIT`** mark the start and end. Look for the bytes `82` and `92`.
- **`8(FP)` and up** are arguments, after a call with {insn}`BSR`. After {insn}`CXP` they begin at `12(FP)`, since MOD is saved too.
- **Negative offsets from FP** are local variables.
- **`(SB)` offsets** are static variables. **`EXT(n)`** belongs to other modules.

See [Writing procedures](../guide/procedures.md).

## Calling conventions

| | Acorn | GENIX C | Definicon C | Pascal, in National's booklet |
|---|---|---|---|---|
| Call | {insn}`CXP` | {insn}`CXP` | {insn}`CXP` | {insn}`BSR` |
| Arguments pushed | last first | last first | last first | first first |
| Removed by | the procedure, `RXP n` | the caller | the caller | the procedure, `RET n` |
| Result | R0, or R0 and R1, or F0 | R0 | R0 | on the stack |
| Registers kept | none | R3 up | R3 up | those it uses |

Sources: {src}`PANOSTRM Calling Standard 2-10` {src}`HLL84 4`. The middle two are from our reading of compiled programs {evidence}`inferred`.

### Acorn's standard

All of Acorn's languages for the 32016 could call each other {src}`PANOSTRM Calling Standard 1`:

- Each argument takes 4 or 8 bytes. Shorter ones are extended. Records and arrays are passed by address.
- **A string is two arguments:** its address and its length, with no zero at the end.
- A result that isn't a simple value goes to a place that the *caller* provides, whose address is pushed last.
- **No register survives a call,** except FP, SP, SB and MOD.

## Favourite tricks

| Code | Means |
|---|---|
| `ADDR @48, TOS` | Push the constant 48. Shorter than `MOVD 48, TOS` |
| `ADDR 8(R0), R1` | Add 8 to a pointer, and put it somewhere else |
| `CMPQD 0, TOS` | Throw away one argument. Nothing uses the comparison |
| `CMPD TOS, TOS` | Throw away two |
| `ADJSPB -12` | Throw away three or more |
| `CMPQD 0, R0`, then `SEQD R0` | The `!` of C |
| `SUBD R1, R1` | Zero, in some hands. {insn}`MOVQD` is as short |
| `DEID` after `MOVQD 0, R1` | Divide unsigned numbers |
| {insn}`MOVST` or {insn}`SKPSi` with `U`, and R4 zero | `strcpy` and `strlen` of C |

## Switches

`CASEW table[R1:W]` is a `switch` in C or a `CASE` in Pascal. The table follows, and holds distances from the {insn}`CASEi` itself. **A disassembler that doesn't know this takes the table for instructions.**

An array with several dimensions gives a string of {insn}`CHECKi` and {insn}`INDEXi`. This is a sign of Pascal or Modula-2, as C doesn't check.

## Who compiled it?

| Sign | Suggests |
|---|---|
| Strings with a length, not a zero at the end | Acorn |
| {insn}`CHECKi` and {insn}`FLAG` | Pascal or Modula-2 |
| `RXP n` with n not zero | Acorn |
| `CMPQD 0, TOS` after calls | C, from GENIX or Definicon |
| `MOVQi`, always where it fits, and no {insn}`ENTER` at all | Written by hand |

These are only hints {evidence}`inferred`.

## See also

[Disassembling an old program](disassembling.md), [Writing procedures](../guide/procedures.md), [Modules](../architecture/modules.md), [Object formats](object-formats.md)
