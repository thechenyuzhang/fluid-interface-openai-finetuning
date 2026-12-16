# Chat fine-tuning • From examples to held-out evaluation

A small dataset can look convincing when the same conversations appear on both sides of a split. This project makes it possible to inspect that risk before paying for a training job.

## Follow the analysis

[Inspect message structure](chat_fine_tuning_analysis.py), [review the split logic](split_data.py) and examine [the training entry point](run_fine_tuning.py) in that order. Keep the test file out of model and prompt selection.

The checked-in split contains 257 training, 32 evaluation and 33 test conversations. Exact-record comparison cannot detect paraphrases or examples from the same source. Provider jobs in the [training guide](FINE_TUNING_GUIDE.md) are separate, billable operations.

## Offline check

```sh
python3 check_splits.py
```

## Results and limits

The three splits reconstruct all 322 records, including multiplicity. Zero exact records appear in multiple splits. No model was trained.

[Dataset analysis guide at the original revision](https://github.com/thechenyuzhang/fluid-interface-openai-finetuning/blob/b44807e88d8aada950ee4a5ce24e49a7cde41686/README.md)
