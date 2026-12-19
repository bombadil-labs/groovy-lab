<img align="right" width="84" height="84" src="assets/lab-seal.svg" alt="">

# Groovy Lab

**How do worlds become intelligible to observers?**

Groovy Lab is the [Bombadil Labs](https://bombadil-labs.github.io/) laboratory
for observation, memory and intervention in dynamical systems. We build
small worlds where we can inspect the whole state, then restrict what an
observer can see or change. Cellular automata are our first experimental
systems. The program also includes learned dynamics and physical readouts.

## Start with an experiment

[**Can one touch reveal a forgotten bit?**](studies/001-reveal/README.md)
In our first finite experiment, touching the same neighbor separates every
previously hidden center-flip pair for Rule 126. But if the surroundings are
unknown, even trying all 8,192 toggle patterns cannot identify the center bit.
The distinction is between telling two known alternatives apart and decoding
a bit across all possible contexts. **Director experiment, awaiting review.**

Run locally with Python 3.10+ and the standard library.

```sh
python3 studies/001-reveal/replay.py
python3 -m unittest discover -s tests -v
python3 archive/index.py 'history'
```

## Find your way in

- [Archive map](archive/README.md) connects the founding [Groovy Commutator](https://github.com/bombadil-labs/groovy-commutator)
  library, [interactive site](https://bombadil-labs.github.io/groovy-commutator/),
  research notes, graph and unmerged work.
- [Current questions and decisions](STATE.md) tracks experiments, review
  needs and stopping conditions.
- [Lab exchange](exchange/README.md) explains what to bring here and what to
  send to Research, Engineering or MechInterp.
- [First mathematical question](exchange/G001.md) asks how many controlled
  measurements are needed to recover everything a sensor can distinguish.
- [Contributing](CONTRIBUTING.md) gives the minimum information to reproduce
  or challenge a finding.

## Program

1. **Observation and forgetting.** Which hidden differences eventually matter?
2. **Emergence.** When does a lossy description acquire its own dynamics?
3. **Memory.** Where can two different histories survive a common visible reset?
4. **Representation.** Which distinctions make an operation cheaper or possible?
5. **Intervention.** Can an observer change what it is able to know?

A surprising phenomenon, a failed instrument or a good counterexample can
justify a study before there is an application. Record what would change
your mind and let the next experiment discriminate between explanations.
