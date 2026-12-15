"""Can one fixed intervention reveal an otherwise invisible center flip?

The source window is [-6,6]. Shrinking valid convolutions avoid ring seams.
Only jet coordinates [-3,3] can differ because the jet has radius <= 3.
"""
from itertools import product
import json


def step(rule, x):
    return tuple((rule >> (4*a + 2*b + c)) & 1 for a,b,c in zip(x,x[1:],x[2:]))


def xor(x, y):
    return tuple(a ^ b for a,b in zip(x,y,strict=True))


def jet(rule, x):
    def h(s):
        return step(rule, s)

    def d(s):
        return xor(s[1:-1], h(s))

    def g(s):
        return xor(d(h(s)), h(d(s)))

    first = g(x)
    second = xor(g(h(x)), h(first))
    return tuple(zip(first[1:-1], second, strict=True))


def flip(x, offset):
    pos = len(x)//2 + offset
    return x[:pos] + (1-x[pos],) + x[pos+1:]


def audit(rule):
    table = {x: jet(rule,x) for x in product((0,1), repeat=13)}
    hidden = [x for x in table if x[6] == 0 and table[x] == table[flip(x,0)]]
    # The same external toggle is applied to both possible source worlds.
    def revealed(x, offset):
        y = flip(x,offset)
        return table[y] != table[flip(y,0)]
    counts = {str(i):sum(revealed(x,i) for x in hidden) for i in range(-6,7)}
    witness = next((x for x in hidden if revealed(x,1)), None)
    # Each intervention starts from another copy of the SAME initial state.
    def decode(offsets):
        seen = {}
        conflicts = set()
        witness_pair = None
        for x, baseline in table.items():
            signature = (baseline,) + tuple(table[flip(x,i)] for i in offsets)
            other = seen.setdefault(signature,x)
            if other[6] != x[6]:
                conflicts.add(signature)
                if witness_pair is None:
                    witness_pair = [''.join(map(str,y)) for y in (other,x)]
        return dict(classes=len(seen), ambiguous=len(conflicts), witness=witness_pair)

    schedules = [(),(1,),(-1,1),(-1,0,1),tuple(range(-6,7))]
    # Equal responses to EVERY XOR mask iff the pair difference is a period.
    values = list(table.values())  # product order is increasing binary integer
    if len(set(values)) == 1:
        periods = list(range(len(values)))
    else:
        periods = [d for d,v in enumerate(values) if v == values[0]
                   and all(values[i ^ d] == y for i,y in enumerate(values))]
    return dict(all_masks=dict(period_count=len(periods),
                               classes=len(values)//len(periods),
                               nonzero_example=periods[1] if len(periods)>1 else None),
                decoding={','.join(map(str,seq)) or 'passive':decode(seq) for seq in schedules},
                hidden=len(hidden),
                coalesced_after_one_step=sum(step(rule,x) == step(rule,flip(x,0)) for x in hidden),
                revealed_by_offset=counts,
                example_zero_center=''.join(map(str,witness)) if witness else None)


if __name__ == '__main__':
    print(json.dumps({r:audit(r) for r in (18,126,90)},indent=2))
