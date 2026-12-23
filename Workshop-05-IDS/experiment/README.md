# Can I recover the scores from the predictions?

I saved four confusion matrices in the original experiment. Each row represents a true class and each column a predicted class. This folder contains aggregate results only.

## Check the original run

Open the [worked notebook](Review.ipynb) or run `python verify.py` in this folder with Python 3.12. It uses only the standard library. It checks [my original results](original.csv) against [the four matrices](confusion.json) without fitting a model.

There were 19 labels in the sample and 13 in the test partition. I averaged recall over the 13 represented labels for balanced accuracy. Macro F1 covers all 19 labels, with undefined scores set to zero. Each wrong prediction contributes one false positive and one false negative across the one-vs-rest tables. Adding those two columns would count each mistake twice.

## Repeat the fit

I sampled 62,516 records with replacement, using 62,516 as the seed. I grouped identical feature and label rows before taking the first split of a shuffled five-fold StratifiedGroupKFold. No duplicate group crossed the split. I fitted imputation, scaling and one-hot encoding on the training rows only.

The [evaluation script](evaluate_ids.py) takes a local copy of the unmodified [KDD Cup 1999 ten percent file](https://github.com/awantik/pyspark-learning/blob/master/kddcup.data_10_percent.gz). The file I used had 494,021 rows. See [UCI’s dataset description](https://archive.ics.uci.edu/dataset/130/kdd) for its scope. In an isolated Python 3.12 environment run

```sh
python -m pip install -r requirements.txt
python evaluate_ids.py kddcup.data_10_percent.gz
```

The file name can differ. The script reads the given path and prints the scores without fetching data. It reports a single split. Some rare labels have only one example, so a warning about class counts is expected.

## What changed

The [repeat run](repeat.csv) gave the same four error counts and the same three tree-based score sets to four decimals. Logistic regression made 80 errors both times. Its balanced accuracy moved from 0.9141 to 0.9115 and its macro F1 from 0.5664 to 0.5620. Repeating the fit from the saved sample CSV gave the same rounded scores as the source archive. I have not isolated the reason for the change. The original matrices remain the basis of the report.

[Return to Week 5](../README.md)
