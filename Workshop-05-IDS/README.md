[← W04](../Workshop-04-Threat-Modelling/README.md) · [Index](../README.md) · [W06 →](../Workshop-06-Dark-Web/README.md)

**6CS031   /   Week 05   /   DREAD and intrusion detection**

# Which errors would I accept?

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv) · [Reproduce the comparison](experiment/README.md)

A customer disputes a debit and says the machine dispensed nothing. In my teller model I would match the approval and ledger entry to the dispenser’s response on flow F10. A missing receipt would trigger reconciliation. Repeating the request with the same transaction ID should never release cash twice.

![Errors on 28,996 held-out records. Decision tree 20, Random forest 9, Extra trees 24, Logistic regression 80.](evidence/comparison.svg)

## When the headline result changes

In the separate intrusion detection exercise I drew 62,516 rows with replacement from the ten percent KDD Cup 1999 file. I kept identical labelled records together and used the first grouped split. The resulting test set held 28,996 rows. I fitted the transformations on the training partition.

The random forest made the fewest mistakes. The decision tree caught all three nmap examples and the forest caught two. The tree also led narrowly on macro F1. Its feature plot shows how heavily the fitted tree relied on destination bytes.

## The hardest result to interpret

All four models missed the only buffer_overflow example. Other labels had no test cases and contributed zero to the macro average. A missed case tells me a model failed once. An absent class tells me I have yet to test it. I would repeat the grouped evaluation and check recent traffic before recommending a model. In a repeat run the logistic model again made 80 errors, with macro F1 of 0.5620 against the original 0.5664. I kept both runs separate.

## Withdrawal risk and detection errors

I reviewed 17 of 36 threats in my withdrawal model. Input tampering and interception each scored 14 out of 15 under DREAD. For a disputed debit, I would reconcile the ledger entry with the dispenser receipt. Separately, I compared four intrusion classifiers on the same 28,996 held-out KDD Cup records.

| Classifier | Accuracy and errors | Balanced accuracy and macro F1 |
| :--- | :--- | :--- |
| Decision tree | 0.9993 (20 errors) | 0.8986 and 0.6078 |
| Random forest | 0.9997 (9 errors) | 0.8811 and 0.6072 |
| Extra trees | 0.9992 (24 errors) | 0.9113 and 0.6061 |
| Logistic regression | 0.9972 (80 errors) | 0.9141 and 0.5664 |

I grouped duplicates before splitting the 62,516 records and fitted preprocessing on the 33,520 training rows. The forest made eleven fewer errors than the tree, yet the tree recognised all three cases of one rare class and the forest recognised two. All four models missed the only case of another class. I would repeat the grouped evaluation before choosing a classifier.

![Destination bytes ranked first in my fitted decision tree. Importance here measures the reduction in impurity.](evidence/importance.png)

*Destination bytes ranked first in my fitted decision tree. Importance here measures the reduction in impurity.*

**Replication note.** The saved confusion matrices reproduce the original table. Repeating the fit changed logistic regression’s balanced accuracy from 0.9141 to 0.9115. [Compare both runs and check the calculations](experiment/README.md).

## Sources and scope

My teller threat register, saved notebook output and grouped KDD Cup 1999 sample. The comparison covers a single split.

- [UCI • KDD Cup 1999 data](https://archive.ics.uci.edu/dataset/130/kdd)
- [Ten percent dataset • Source mirror](https://github.com/awantik/pyspark-learning/blob/master/kddcup.data_10_percent.gz)

---

[← W04](../Workshop-04-Threat-Modelling/README.md) · [Index](../README.md) · [W06 →](../Workshop-06-Dark-Web/README.md)
