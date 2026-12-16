# Chat fine-tuning · From examples to held-out evaluation

A small dataset can look convincing when the same conversations appear on both sides of a split. This project makes it possible to inspect that risk before paying for a training job.

I developed the fine-tuning workflow in collaboration with Michelle Kim in the Fluid Interfaces group at the MIT Media Lab. My work focused on preparing conversations, iterating on the model workflow and making the transition from formatted examples to an evaluation split inspectable.

## What can leak across a split?

Consider two fictional training requests, “Summarize the lesson in one line” and “Give me a one-sentence lesson recap.” They could describe the same original lesson. An exact comparison would count them as different records even if the answers came from the same source.

This repository makes the first check reproducible and identifies where a deeper evaluation should start.

| File | Conversations | Intended use |
|---|---:|---|
| `data/train.jsonl` | 257 | Fit the model |
| `data/eval.jsonl` | 32 | Compare development choices |
| `data/test.jsonl` | 33 | Evaluate the selected configuration once |

## Verify the split locally

```sh
python3 check_splits.py
```

The [checker](check_splits.py) reads complete message records and sorts object keys before comparing them. Two copies within a file still count twice. A simple set comparison would lose that information and could hide missing rows.

All **322** source records were accounted for with their original multiplicities. **Zero exact records** appeared in more than one split. No conversations are printed and the check makes no provider requests.

## From data preparation to evaluation

[Inspect message structure](chat_fine_tuning_analysis.py), [review the split logic](split_data.py) and examine [the training entry point](run_fine_tuning.py) in that order. Keep the test file out of model and prompt selection.

Provider jobs in the [training guide](FINE_TUNING_GUIDE.md) are separate, billable operations.

For a stronger test, group examples by original conversation or source before splitting. Compare a fixed baseline and the adapted model on the same held-out prompts, using a rubric chosen in advance. Keep the split audit alongside the comparison so a reader can distinguish a clean partition from evidence of model improvement. The current check measures partition integrity only.

[Dataset analysis guide (archive)](https://github.com/thechenyuzhang/fluid-interface-openai-finetuning/blob/b44807e88d8aada950ee4a5ce24e49a7cde41686/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
