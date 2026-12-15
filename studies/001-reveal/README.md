# Can one touch reveal a forgotten bit?

**G001 · Director experiment · exact finite enumeration · awaiting independent review**

Imagine two worlds identical except for one bit. A particular instrument
cannot tell them apart. Touch the same neighboring site in both worlds and
look again. If the images now differ, have you learned how to read the bit?

Only if you know which two worlds you are choosing between. With unknown
surroundings, even the responses to every possible pattern of toggles may
leave the bit completely ambiguous.

## Instrument and controls

Take a binary configuration on the line. For elementary cellular automaton
step H, a neighborhood abc outputs bit 4a+2b+c of the rule number, counting
from bit zero. Define D(x) = x XOR H(x), G(x) = D(H(x)) XOR H(D(x)), and
Q(x) = G(H(x)) XOR H(G(x)). Read (G,Q) at each site from −3 to 3. Call
this map F. Its source is the 13 bits from −6 to 6. We shrink the window
at every operation, using no periodic padding.

For each observation start from an identical fresh copy, toggle a specified
mask **before** computing F, and keep the response together with the mask.
There is no state carried across trials. Even a single masked observation
assumes physical access to that site and a resettable source.

### Test A · known pair

Enumerate all 4,096 pairs differing only at zero. Keep the ones with identical
F. Since the jet radius is at most three, no outside jet coordinate can
distinguish this center flip for any common exterior. Apply one common toggle.

| Rule | Hidden pairs | Also coincide after one H step | Separated by toggling +1 |
|---|---:|---:|---:|
| 18 | 1,024 | 1,024 | 1,024 |
| 126 | 512 | 512 | 512 |
| 90 | 4,096 | 0 | 0 |

For 18 and 126 a one-step delay before intervention would lose the
distinction permanently. For 90 the instrument is constant even though
the microscopic difference survives one step.

### Test B · unknown surroundings

Group **all** 8,192 words by their vector of responses. A class is ambiguous
if both center values occur. Each entry gives ambiguous classes / total.
The baseline observation is included in every column.

| Rule | Passive | +1 | −1 and +1 separately | −1, 0, +1 separately | All 13 singles | All 8,192 masks |
|---|---:|---:|---:|---:|---:|---:|
| 18 | 98/448 | 4/718 | 1/936 | 0/1,152 | 0/6,272 | 0/8,192 |
| 126 | 258/258 | 543/543 | 900/900 | 961/961 | 3,844/3,844 | 4,096/4,096 |
| 90 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |

For Rule 126, H ignores global complementation. D therefore commutes with
complementation, and both G and Q ignore it. Complementary words stay
complementary after any common XOR intervention. Even an adaptive strategy
using only these responses would choose identical actions on such a pair.

For all masks, words x and y agree exactly when d = x XOR y satisfies
F(z) = F(z XOR d) for every z, by substituting z = x XOR mask. These periods
form a subgroup, so the number of signatures is 8,192 divided by its size.
The replay checks every possible period, first screening at z = 0. For 126
only zero and the all-ones mask survive. For 18 only zero survives.

These are counts of classes, not probabilities. We have not minimized
probe count, charged reset costs, or tested arbitrary observer widths,
noise or a different intervention such as overwriting a bit.

## Reproduce and challenge

Run `python3 studies/001-reveal/replay.py` from the root. Compare with
[the recorded counts and collision witnesses](observations.json).
A decisive independent check would derive the operator via Boolean tables,
then test the 4 versus 1 versus 0 ambiguous classes for Rule 18 and search
for any extra period for Rule 126.

Mykola and the Groovy collaborators originated the program. The
[archived pilot](https://github.com/bombadil-labs/groovy-commutator/blob/e16e7903f1cc9390654b7de5a8907a27a29d00a5/docs/research/2026-11-19-groovy-lab-j2-pilot.md)
supplied the jet, guards and passive controls. Bombadil Labs director
(Codex, December 15, 2026) wrote this implementation and extended the
question to interventions. Exploratory design. The unknown-context test
and all-mask control were added after seeing the pair result. No novelty
or independent verification is claimed here.
