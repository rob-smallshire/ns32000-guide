# All the measurements

Every case that we timed, on one NS32016 Rev. K and one NS32081 Rev. D at 6 MHz {src}`PROBE`. We have timed them all again on an NS32016 Rev. R with an NS32081 Rev. E, at 10 MHz: [Chip revisions](revisions.md) lists the few that differ. [How they were made](#how-they-were-made) comes at the end.

- **Timed:** one or more instructions. The figure is for all of them together.
- **Chip alone** {evidence}`modelled`: what the [full model](full-model.md) gives without {term}`refresh`.
- **Traps** are timed with a short handler and its return. These are PROBE7's cases whose names begin `traps-`, except `traps-step` and `traps-flag-clear`. PROBE9's take them apart.
- **On the board** {evidence}`measured`: what we measured, refresh included. A range covers the different values tried, which may be numbers, shift counts or lengths.

The same figures are in the guide's source, as `data/timings.tsv`.

```{all-timings}
```

(how-they-were-made)=
## How they were made

Each case repeats its instructions 8 to 64 times in a loop, and runs the loop for about a second with interrupts off. The time comes from the host computer's clock, which counts hundredths of a second. The program reads it many
times around each tick, so it knows the time to a few ten-thousandths of a second. That is better than one clock for each instruction.

The table gives the difference between that loop and a second one, its *baseline*, divided by the number of repeats. The baseline has the same loop instructions and any set-up.

**Small differences don't mean much.** Refresh can add from nothing to 4%, and it depends on how a loop falls in step with it. An error of one clock in a short instruction is quite possible.

**A single instruction in a real program can differ,** because of what comes before and after. See the [cost model](cost-model.md).

**You can check all this.** [ns32k-probe](https://github.com/rob-smallshire/ns32k-probe) has the programs, the files that came back from the hardware, and the steps to run it all again on your own machine.
