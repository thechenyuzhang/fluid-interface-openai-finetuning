# Can a fine-tuning split pass its checks and still leak information?

**MIT Media Lab · Fluid Interfaces**

I implemented and iterated on a supervised chat fine-tuning workflow in collaboration with Michelle Kim. Before choosing a model or launching a job, I wanted to know whether every conversation could be traced to a single partition.

The [offline audit](check_splits.py) accounts for **all 322 source records** with **zero exact records shared across splits**. A more difficult question survives that check. Could two different conversations teach and test the same underlying example?

| File | Conversations | Intended use |
|---|---:|---|
| `data/train.jsonl` | 257 | Fit the model |
| `data/eval.jsonl` | 32 | Compare development choices |
| `data/test.jsonl` | 33 | Evaluate the selected configuration once |

## A near duplicate that gets through

Imagine the same lesson generated two exercises.

| Training request | Test request |
|---|---|
| “Summarize the lesson in one line.” | “Give me a one-sentence recap of the lesson.” |

An exact record check correctly treats these as different inputs. If both answers came from the same lesson, a strong test result could reflect familiarity with that material. For a claim about transfer to new lessons, I would assign whole lessons to partitions before writing the JSONL files.

## Verify the split locally

```sh
python3 check_splits.py
```

Run from the repository root with Python 3. The audit validates the presence of messages, normalizes key order and counts occurrences of each complete record. If a source example appears twice, losing one copy changes the count even though a set of unique records would look identical. The check prints counts only and needs no provider credentials.

<details>
<summary>Trace the preparation and training workflow</summary>

[Inspect message structure](chat_fine_tuning_analysis.py), [review the split logic](split_data.py) and examine [the training entry point](run_fine_tuning.py) in that order. Keep the test file out of model and prompt selection.

Provider jobs in the [training guide](FINE_TUNING_GUIDE.md) are separate, billable operations.

Keep the final 33 conversations untouched until the model and rubric are fixed. Compare the base and adapted models on identical prompts and report the paired outcomes. The current audit establishes partition integrity only.

[Dataset analysis guide (archive)](https://github.com/thechenyuzhang/fluid-interface-openai-finetuning/blob/b44807e88d8aada950ee4a5ce24e49a7cde41686/README.md)

</details>

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
