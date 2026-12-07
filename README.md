# PhD Experiments: CNN/DailyMail system summaries

System-generated summaries of the CNN/DailyMail (non-anonymized) dataset from several
pre-trained abstractive summarizers, with the gold references and source articles,
plus the scripts used to generate and match them.

Every file in a split is line-aligned: line *i* of each summary file, the gold file and
the source (`Query*.source`) file refers to the same article.

## After cloning

Large files are gzip-compressed (and the training articles split into parts) to stay
under GitHub's 100 MB file limit. To restore the original files, run:

```bash
python3 scripts/unpack_data.py
```

## `cnndm-summaries/`

| Split | Articles | Folder |
|---|---|---|
| Test | 11,490 | `test/` |
| Validation | 13,368 | `validation/` |
| Training | 287,227 | `train/` |

| Model | Test | Validation | Training |
|---|---|---|---|
| BART (`facebook/bart-large-cnn`) | `BART-test.txt` | `BART.txt` | `BART.txt.gz` |
| BRIO | `Brio-test.txt` | `BRIO.txt` | `BRIO-Uncased.txt.gz` |
| DistilBART (`sshleifer/distilbart-cnn-12-6`) | `DistilBart-test.txt` | `DISTILBART.txt` | `DISTILBART.txt.gz` |
| PEGASUS (`google/pegasus-cnn_dailymail`) | `Pegasus-test.txt` | `PEGASUS.txt` | `PEGASUS.txt.gz` |
| ProphetNet | `Prophetnet-test.txt` | `PROPHETNET-Uncased.txt` | `PROPHETNET-Uncased.txt.gz` |
| T5 | `T5-Test.txt` | `T5.txt` | `T5.txt.gz` |
| Gold reference | `Gold-Dataset.target` | `Gold-Dataset.target` | `Gold-Dataset.txt.gz` |
| Source articles | `Query.source` | `Query-Validation.source.gz` | `Query-Training.source.gz.part00`–`04` |

Other files:

- `test/SystemGenerated-BART.txt`: an additional BART system output on the test set.
- `validation/Query.source`: a second validation source file, kept as found.
- `train/pending/`: RoBERTa (`Roberta.txt.gz`) and SimCLS (`SimCLS.txt`) outputs on the training set.

## `scripts/`

- `generation/`: `BART.py`, `DistilBart.py`, `PEGASUS.py`, `BRIOSum.py` (+ `BRIOSum_v2.py`),
  and `Bartxsum.py` (runs `facebook/bart-large-xsum` on the CNN/DM training articles).
  Paths inside point to the original GPU server (`/home/...`); edit them before re-running.
- `lsi-matching/`: LSI similarity matching between system summaries and references
  (training and validation, single and multi-reference variants).
  The candidate pool used in the thesis is BART, BRIO, DistilBART, PEGASUS and the gold
  reference. The ProphetNet and T5 summaries are provided for completeness but are not part
  of this pool.
- `evaluation/Eval.py`: ROUGE evaluation commands (Stanford PTBTokenizer + files2rouge).
- `screen-helpers/`: helpers for running jobs inside `screen` sessions.
- `unpack_data.py`: restores the compressed data files.

## `fine-tune/`

GPT fine-tuning experiments, kept as found.

- `fine-tune1/`: data preparation (`gpt-format.py`, `split.py`, `testdata.py`,
  `removeidandreference.py`), train/validation JSONL files, and `New/` with a later
  run's dataset, formatted test set and fine-tuned model results.
- `fine-tune2/`: `GPT-format.py`, `split.py`, train/validation/test JSONL and outputs;
  `SummEvalExended/` holds scripts that extend SummEval with CNN/DM articles
  (`articles.py`, `articles2.py`, `addabstract.py`) and a copy of the original
  CNN/DM test set (`cnndm-test-set-original/`).

## `other-experiments/`

- `evaluation-metric/`: evaluation-metric experiments. `Scripts/` (`Article-System.py`,
  `System-Reference.py`, `Merger.py`, `Json to Jsonl converter.py`) and their
  JSON/JSONL inputs and outputs (`Eval-1`–`Eval-3`, merged and scored files).
- `bert-roberta/`: `BERT.py`, `roberta.py`, `pred.py` with `train_xl.jsonl` and `dev.jsonl`.

## `third-party/simcls-pytorch/`

A copy of the open-source SimCLS PyTorch implementation (MIT licence, see its
`LICENSE`), used for the SimCLS outputs in `cnndm-summaries/train/pending/`.
`SIMCLSSum.py` is the added script that generated them.

## XSum

`xsum-summaries/test/` holds the XSum test-set files: the source articles (`Query.source`),
the gold summaries (`Gold-Dataset.target`) and the summaries of BART, BRIO, DistilBART, PEGASUS,
ProphetNet and T5 (`*-test.txt`), plus `SystemGenerated-BART.txt`. `Bartxsum.py` is also included.

## Data licence

The source articles and gold summaries come from the CNN/DailyMail dataset and remain
under their original terms. Keep this repository private unless redistribution is permitted.

## Maintainer

Maintained by Abhishekbrao.
