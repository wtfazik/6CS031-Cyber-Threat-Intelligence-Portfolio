# How the test split changed my IDS decision

The original test split suggested that logistic regression missed the fewest attacks. Across five held-out partitions of the personalised sample, **Extra Trees missed 17 attacks**, compared with 26 for logistic regression. **Random Forest generated five false alarms**, the lowest total. I would shortlist the forest for a queue with very limited review capacity.

[Week 5](../README.md) · [Worked notebook](Review.ipynb) · [Check the matrices](verify.py) · [Training script](evaluate_ids.py)

## 1. Reconstructing the original decision

I used [KDD Cup 1999](https://archive.ics.uci.edu/dataset/130/kdd) because the lab requires a personalised sample. I followed the worksheet's sampling rule, drawing 62,516 rows with replacement from the 494,021-row [ten percent archive](https://github.com/awantik/pyspark-learning/blob/master/kddcup.data_10_percent.gz). The random seed was 62516. Excluding the source row number left 41 predictors and one label.

The [original confusion matrices](confusion.json) use rows for actual classes and columns for predictions. A miss is an attack classified as normal. A false alarm is normal traffic classified as an attack. The other errors confuse two attack labels. The two one-vs-rest error columns in [the original scores](original.csv) each count every wrong prediction, so adding them would double-count errors.

| Original model | Misses | False alarms | Wrong attack label | All errors |
| :--- | :--- | :--- | :--- | :--- |
| Decision tree | 7 | 10 | 3 | 20 |
| Random forest | 7 | 1 | 1 | 9 |
| Extra trees | 4 | 17 | 3 | 24 |
| Logistic regression | 2 | 74 | 4 | 80 |

The original logistic fit had macro F1 of 0.5664. The [earlier repeat](repeat.csv) and the new fold 1 run both gave 0.5620. The new fit made three misses and 73 false alarms. The total stayed at 80. I could recover the original scores from the saved predictions but could not isolate the cause of the training difference.

## 2. Why the first fold was unusual

I grouped rows with identical predictors and class labels, then shuffled the groups with a fixed seed using [StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html). One identical smurf group contained 24,111 rows. Dividing the sample into five equal parts would allow about 12,503 rows per part. The largest group alone exceeded that size. Keeping those rows together prevented exact labelled duplicates from crossing the split, at the cost of uneven folds.

| Fold | Train | Test | Train smurf | Test smurf | Test labels |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 33,520 | 28,996 | 33.37% | 83.15% | 13 |
| 2 | 53,373 | 9,143 | 58.16% | 46.57% | 13 |
| 3 | 53,871 | 8,645 | 59.18% | 39.50% | 15 |
| 4 | 54,650 | 7,866 | 61.38% | 22.29% | 19 |
| 5 | 54,650 | 7,866 | 61.37% | 22.39% | 15 |

The tree identified three of three nmap cases in the original test, and the forest identified two. Every model missed the single buffer_overflow case. Some labels have only one example across the entire sample. Their absence from a test partition says nothing about a model's ability to recognise them.

## 3. Five folds, two data treatments

I fitted median imputation and scaling for numerical features, and most-frequent imputation and one-hot encoding for categorical features on each training partition. The four model specifications stayed fixed. I then removed exact labelled duplicates and repeated the procedure on 22,463 rows. This sensitivity check changes the class mix and the split, so it cannot isolate a causal effect of deduplication.

Each score is an unweighted mean ± sample standard deviation over five folds. Balanced accuracy averages recall over classes present in that test fold. Macro F1 keeps all 19 labels and assigns zero to undefined scores. Error counts below are totals across held-out predictions. Every row is tested once per data treatment.

### Personalised sample

| Model | Accuracy | Balanced accuracy | Macro F1 | Misses | False alarms | Other errors |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Decision tree | 0.9965 ± 0.0022 | 0.8457 ± 0.1006 | 0.6467 ± 0.0478 | 45 | 83 | 28 |
| Random forest | 0.9990 ± 0.0007 | 0.8637 ± 0.1108 | 0.6745 ± 0.0456 | 29 | 5 | 15 |
| Extra trees | 0.9978 ± 0.0011 | 0.9019 ± 0.0999 | 0.6902 ± 0.0544 | 17 | 74 | 17 |
| Logistic regression | 0.9923 ± 0.0035 | 0.9160 ± 0.1080 | 0.6379 ± 0.0606 | 26 | 315 | 34 |

### Unique labelled rows

| Model | Accuracy | Balanced accuracy | Macro F1 | Misses | False alarms | Other errors |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Decision tree | 0.9947 ± 0.0021 | 0.8407 ± 0.0498 | 0.6498 ± 0.0449 | 31 | 72 | 17 |
| Random forest | 0.9984 ± 0.0004 | 0.8707 ± 0.0579 | 0.6927 ± 0.0363 | 26 | 4 | 5 |
| Extra trees | 0.9950 ± 0.0009 | 0.8908 ± 0.0571 | 0.6859 ± 0.0250 | 11 | 85 | 16 |
| Logistic regression | 0.9817 ± 0.0010 | 0.9094 ± 0.0690 | 0.6030 ± 0.0153 | 9 | 377 | 25 |

The highest mean macro F1 shifted from Extra Trees to Random Forest after deduplication. On the original sample, Extra Trees avoided 12 misses at the price of 69 extra false alarms compared with the forest. Under a simple binary cost model, Extra Trees becomes cheaper if a miss costs more than 69 / 12 = 5.75 false alarms. This comparison ignores the cost of mislabelling an attack and assumes equal costs within each error type.

The [University of New Brunswick discussion of redundancy in KDD and NSL-KDD](https://www.unb.ca/cic/datasets/nsl.html) explains why repeated observations can bias a classifier. This historical, simulated traffic is suitable for comparing methods in class. A production decision would need a recent, time-separated evaluation with local traffic and an agreed cost per missed event.

## 4. Inspect or reproduce

- [Class counts for both sides of every split](cross-validation/classes.csv)
- [All 40 fits](cross-validation/folds.csv) and [eight summaries](cross-validation/summary.csv)
- [Recalculated confusion matrices and package versions](cross-validation/matrices.json)
- [Original fitted tree feature ranking](../evidence/importance.png)

Run the checks from this directory using Python 3.12. The verification step only needs the standard library. For training, use a fresh virtual environment with the listed packages and a local copy of the archive. No sample files are fetched by the code.

```sh
python verify.py
python -m pip install -r requirements.txt
python evaluate_ids.py kddcup.data_10_percent.gz --output local-run
```

The script requires a new output directory. I used Python 3.12.6 with the versions in [requirements.txt](requirements.txt) and two numerical library threads. A warning about rare classes having fewer than five members is expected. The fold table records fit-time warnings separately. Numerical libraries and solver behaviour may affect retrained estimates. The saved matrices allow checking the published calculations independently.
