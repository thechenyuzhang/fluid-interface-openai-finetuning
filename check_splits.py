"""Compare complete message records, including multiplicity, without printing their contents."""
from collections import Counter
from pathlib import Path
import json


def read(name):
    counts = Counter()
    for number, line in enumerate(Path(f"data/{name}.jsonl").read_text().splitlines(), 1):
        row = json.loads(line)
        if not row.get("messages"):
            raise ValueError(f"Missing messages in {name} row {number}")
        counts[json.dumps(row, sort_keys=True)] += 1
    return counts


source = read("data")
train, evaluation, test = (read(name) for name in ("train", "eval", "test"))
if train + evaluation + test != source:
    raise ValueError("Split files do not reconstruct the source")
shared = (train.keys() & test.keys()) | (train.keys() & evaluation.keys()) | (test.keys() & evaluation.keys())
print("Rows in train, eval, test:", *(sum(c.values()) for c in (train, evaluation, test)))
print("Exact records in multiple splits:", len(shared))
