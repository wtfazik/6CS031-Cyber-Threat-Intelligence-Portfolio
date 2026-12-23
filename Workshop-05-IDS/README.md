[← W04](../Workshop-04-Threat-Modelling/README.md) · [Portfolio index](../README.md) · [W06 →](../Workshop-06-Dark-Web/README.md)

**6CS031   /   Week 05   /   DREAD and intrusion detection**

# Withdrawal risk and detection errors

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [All 17 proposed controls](evidence/controls.csv) · [Full IDS experiment](experiment/README.md) · [Notebook](experiment/Review.ipynb)

> **Finding**  Two teller threats tied at 14 out of 15. In the separate intrusion detection exercise, the model with the fewest false alarms missed 12 more attacks than Extra Trees.
>
> **Decision**  Check teller requests first. I favour Random Forest for a small review team because it produced just five false alarms.

## What a debit can prove

I split the withdrawal into approval, ledger and cash delivery steps (Figure 1). A debit records an instruction. If the dispenser fails afterwards, I need one transaction reference across approval, debit and dispenser receipt to resolve a dispute. A retry on the agency reporting path must never trigger a second debit.

![My original teller model and the threat list in Microsoft Threat Modeling Tool.](evidence/withdrawal.png)

*Figure 1. My original teller model and the threat list in Microsoft Threat Modeling Tool.*

## Why the first split misled me

Logistic regression missed just two attacks in my saved test. A single group of 24,111 identical rows made that split unusual. The smurf class accounted for 83.15% of test traffic and 33.37% of training traffic. I repeated the comparison with five grouped folds. Deduplicating the data changed the macro F1 leader from Extra Trees to Random Forest.

## The price of a missed attack

Across all five folds, Extra Trees avoided 12 misses at the cost of 69 more false alarms than Random Forest. If these are the only costs and they add up linearly, Extra Trees wins when one miss costs more than 5.75 false alarms. The choice could reverse on current traffic. I would test on a recent capture before recommending either model.

## Withdrawal model and DREAD scores

I selected 17 of 36 threats across eight components, 12 flows and two boundaries. DREAD scores run from 1 to 3 for damage, reproducibility, exploitability, affected users and discoverability.

## Selected threats from the withdrawal model

| ID | Flow | Threat | D₁ | R | E | A | D₂ | Total |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2 | F1 | Customer spoofing | 3 | 3 | 2 | 3 | 2 | 13 |
| 23 | F10 | Service spoofing | 3 | 2 | 2 | 3 | 2 | 12 |
| 3 | F1 | Teller input tampering | 3 | 3 | 2 | 3 | 3 | 14 |
| 25 | F10 | Transaction input tampering | 3 | 2 | 2 | 3 | 2 | 12 |
| 4 | F1 | Teller repudiation | 2 | 2 | 2 | 1 | 2 | 9 |
| 26 | F10 | Transaction repudiation | 2 | 2 | 2 | 2 | 2 | 10 |
| 5 | F1 | Request sniffing | 3 | 3 | 2 | 3 | 3 | 14 |
| 19 | F8 | Weak resource access | 3 | 2 | 2 | 3 | 2 | 12 |
| 6 | F1 | Teller process crash | 2 | 3 | 2 | 3 | 3 | 13 |
| 28 | F10 | Transaction interruption | 3 | 2 | 2 | 3 | 2 | 12 |
| 9 | F1 | Teller code execution | 3 | 2 | 2 | 3 | 2 | 12 |
| 10 | F1 | Execution-flow change | 3 | 2 | 2 | 3 | 2 | 12 |
| 16 | F7 | Ledger destination spoofing | 3 | 2 | 2 | 3 | 2 | 12 |
| 17 | F7 | Resource exhaustion | 3 | 2 | 2 | 3 | 2 | 12 |
| 18 | F8 | Ledger source spoofing | 3 | 2 | 2 | 3 | 2 | 12 |
| 21 | F9 | Dispenser repudiation | 2 | 2 | 2 | 2 | 2 | 10 |
| 22 | F9 | Dispense-flow interruption | 3 | 2 | 2 | 3 | 2 | 12 |

[Download this table as CSV](evidence/observations.csv)

![Agency reporting adds F13–F15. Authenticate the recipient and minimise disclosures.](evidence/reporting.png)

*Figure 2. Agency reporting adds F13–F15. Authenticate the recipient and minimise disclosures.*

High risk starts at 12, medium at 8. Cases 3 and 5 affect many accounts. Exploitability scores 2 because harm depends on a validation or transport failure. Check the approved amount and protect the request in transit.

[Read the proposed control for each model entry](evidence/controls.csv)

## The effect of repeated records

I sampled 62,516 KDD Cup 1999 records with replacement. I grouped identical labelled rows and fitted preprocessing inside each fold. I repeated all four models on the 22,463 distinct rows.

## Five-fold evaluation of the intrusion detectors

| Model | Sample macro F1 | Misses | False alarms | Unique macro F1 |
| :--- | :--- | :--- | :--- | :--- |
| Decision tree | 0.6467 ± 0.0478 | 45 | 83 | 0.6498 |
| Random forest | 0.6745 ± 0.0456 | 29 | 5 | 0.6927 |
| Extra trees | 0.6902 ± 0.0544 | 17 | 74 | 0.6859 |
| Logistic regression | 0.6379 ± 0.0606 | 26 | 315 | 0.6030 |

[Download this table as CSV](evidence/assessment.csv)

Macro F1 averages five folds across 19 labels. The spread is one standard deviation. Misses count attacks classified as normal. False alarms count the reverse. Both are totals. Removing repeats changed class proportions, partitions and the ranking. Some folds lacked rare classes.

![Original tree, top 20 features by impurity reduction.](evidence/importance.png)

*Figure 3. Original tree, top 20 features by impurity reduction.*

Destination bytes ranked first in this tree. I would check stability on recent traffic before using this historical pattern to guide monitoring.

[See the training settings, original predictions, class counts and 40 verification results](experiment/README.md).

## Evidence and references

My teller model, DREAD worksheet, original confusion matrices and 40 repeated fits on KDD Cup 1999.

- [UCI. KDD Cup 1999 data](https://archive.ics.uci.edu/dataset/130/kdd)
- [University of New Brunswick. Duplicate records in KDD](https://www.unb.ca/cic/datasets/nsl.html)
- [scikit-learn. StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html)

---

[← W04](../Workshop-04-Threat-Modelling/README.md) · [Portfolio index](../README.md) · [W06 →](../Workshop-06-Dark-Web/README.md)
