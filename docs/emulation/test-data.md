# Test data

These are files of tab-separated text, for a program to read.

| File | Contents | In |
|---|---|---|
| `instructions.tsv` | Every instruction: fields of the encoding, kinds of operand and how they are used | This guide, `data/` |
| `semantics.toml` | What each does, with its flags and traps | This guide, `data/` |
| `examples.json` | Every example in this guide, with its bytes | This guide, `data/` |
| `test-vectors.tsv` | 140 worked examples from National's manuals, with their bytes | `ns32k-research`, `docs/spec/` |
| `test-vectors-embedded.tsv` | More for the embedded processors, and encodings that must be refused | `ns32k-research`, `docs/spec/` |
| `timings.tsv` | Clocks for each case that we timed | This guide, `data/` |
| `timing-oracle.tsv` | Clocks for each of 3,067 loops, with the values in the registers | [ns32k-probe](https://github.com/rob-smallshire/ns32k-probe), `results/` |

## Testing a decoder

Decode the `hex` of each row of `test-vectors.tsv`, and compare with `source`. Leave out rows marked `erratum`: the manual printed the wrong bytes.

Then try all 65,536 pairs of first bytes, followed by zeros. None should crash it, and each should give an instruction or be refused.

## Testing results

National's examples have few results. These are more use:

- **The examples in this guide** that have a table of values. The guide's own tests work them out again.
- **PROBE,** a program from our [ns32k-probe](https://github.com/rob-smallshire/ns32k-probe) project that runs on an Acorn 32016. It does 45 tests of doubtful cases and saves a file, and a second program compares that with ours from real hardware.
- **PROBE6,** from the same project, with 377 more. [What the manuals leave open](open-behaviour.md) sums up the results. Two of its tests crash an NS32016 Rev. K: those that write to a constant.
- **PROBE8,** with 355 more, on the questions that PROBE6 raised. One of its tests stops a Rev. K, again by writing to a constant.
- **CONFORM,** five programs from the same project that run on the emulated machine and say pass or fail. They hold over 1,000 tests, of nearly every instruction, and have been checked on a real board.
  Their [documentation](https://github.com/rob-smallshire/ns32k-probe/blob/master/docs/conform.md) tells where each expectation comes from.

## Testing times

Each row of `timing-oracle.tsv` is one loop:

| Column | Meaning |
|---|---|
| `start`, `loop` | Addresses of the code, and of the top of its loop |
| `unroll` | How many times the body is repeated in the loop |
| `r0` to `r6`, `f0` to `f7` | What the registers contain, in hexadecimal |
| `body` | The instructions |
| `measured` | Clocks for one pass of the loop, on our board |
| `model` | The same from our model, with that board's refresh |
| `model_no_refresh` | The same without refresh |

Without the board's refresh, compare with the last column. The programs themselves are in the folders beside the file, with each probe's results, so there is no need to assemble anything.

## See also

[Timing an emulator](timing.md), [All the measurements](../timing/measurements.md), [A decoding algorithm](../encoding/decoding.md)
