# Reading the founding archive

Snapshot of [main at b7dae73](https://github.com/bombadil-labs/groovy-commutator/tree/b7dae73753ae4910f5373422d4dd76635c24e6bc)
and [17 draft heads](pulls.json), observed December 15, 2026.
The archive remains authoritative for its code, raw observations, historical
corrections, public explorer and original authorship. No branches were merged
by this inventory. Its parked searches stay parked.

## What came over

[The local index](catalog.json) contains metadata for 166 registered research
notes (20 in the root registry and 146 in shards), 204 knowledge nodes and
301 typed edges on main. It preserves source labels including superseded
and refuted work. The 123 notes labeled exact are source descriptions,
not 123 new verifications. For edge reasons read the [original graph](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/site/content/knowledge.json).
Search titles, IDs, paths and status offline, including draft differences:

```sh
python3 archive/index.py 'refuted'
python3 archive/index.py 'rule110-full-line'
python3 archive/index.py 'repair'
```

This is a discovery index. It omits full text, raw data and unregistered
material outside the listed note paths. Draft differences concern indexed
fields only. A note can be revised without a title change.

## First reading order

1. [Findings](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/FINDINGS.md)
   and [boundaries](https://github.com/bombadil-labs/groovy-commutator/blob/b7dae73753ae4910f5373422d4dd76635c24e6bc/docs/research/2026-09-21-research-boundaries.md).
   Start with distinctions between a wrong update law, genuine information
   loss and a finite-domain artifact.
2. [October integration draft #330](https://github.com/bombadil-labs/groovy-commutator/pull/330).
   All 13 earlier open heads (#316 and #318–329) are ancestors of the pinned
   integration head. Review the integration once, retaining original credit
   and any conflicts. It adds 17 registered slugs and changes one existing
   note's indexed metadata. Ancestry alone says nothing about correctness.
3. [Jet pilot #331](https://github.com/bombadil-labs/groovy-commutator/pull/331)
   and [Rule 110 #332](https://github.com/bombadil-labs/groovy-commutator/pull/332)
   have standalone notes outside the main registry. Preserve the difference
   between fair-IID reconstruction and reconstruction for every source.
4. [Phase scramble #334](https://github.com/bombadil-labs/groovy-commutator/pull/334)
   supplies the next memory case. Retain the failed transfer and tiny matched
   sample alongside the positive oscillator observation.

## Verify without executing upstream code

From this repository, with a full source clone and the captured heads available:

```sh
git clone https://github.com/bombadil-labs/groovy-commutator.git ../groovy-commutator
git -C ../groovy-commutator fetch origin '+refs/pull/3*/head:refs/remotes/origin/pr/3*'
python3 archive/index.py --verify ../groovy-commutator
```

A force-push can make a pin unavailable. Report that gap. Do not substitute
a newer head. To refresh, review new heads and their relationships, then
update the pins, generator, snapshot and counts together in a PR.
