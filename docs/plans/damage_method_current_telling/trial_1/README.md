<!--
author: owner-directed (Divy) · agent-drafted
created: 2026-12-21
updated: 2026-12-21
status: active
scope: The evidence behind trial 1: what the six builders were asked and wrote, what the three markers answered, and the scripts that score them. The reading of it is in ../trial_coastal_house.md. These are test records, not curves to use.
-->

# Trial 1 · the evidence

**These six curves are test answers. None is a cell, and none should be used.** One holds a known error
([what was found](../trial_coastal_house.md#4--what-does-each-one-say-about-itself-cannot-tell)).

| Here | What it is |
|---|---|
| [`question.md`](question.md) | What every builder was asked, word for word |
| `runs/<arm>_<run>/` | Each builder's `result.md`, `curve.csv` and `log.md`, unchanged. Arms: `with` these pages, `without` them (the one-page brief), `before` (the older pages) |
| [`marks.json`](marks.json) | The three markers' answers and reasons, by run, with the letter each marker saw |
| [`score.py`](score.py), [`decision.py`](decision.py) | The two marks, unchanged since before the first run |
| [`fetch.py`](fetch.py), [`recheck.py`](recheck.py) | Fetch the public records; recompute every figure on the result page |

```bash
python fetch.py && python recheck.py
```

FEMA's table changes, so a later fetch may hold other records. The main score uses the October 2026 band means and counts,
fixed inside `score.py`.
