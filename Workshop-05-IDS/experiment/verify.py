"""Recompute the four reported scores from my saved confusion matrices."""
import csv
import json
from math import isclose
from pathlib import Path

folder = Path(__file__).resolve().parent
matrices = json.loads((folder / "confusion.json").read_text(encoding="utf-8"))
with (folder / "original.csv").open(encoding="utf-8") as stream:
    scores = {row["model"]: row for row in csv.DictReader(stream)}
assert set(matrices) == set(scores) and len(scores) == 4

for name, run in matrices.items():
    matrix, labels = run["matrix"], run["labels"]
    assert len(matrix) == len(labels) == 19
    assert all(len(row) == 19 for row in matrix)
    actual = list(map(sum, matrix))
    predicted = list(map(sum, zip(*matrix)))
    hits = [row[i] for i, row in enumerate(matrix)]
    assert sum(actual) == 28996
    recalls = [h / a for h, a in zip(hits, actual) if a]
    f1 = [2*h/(a+p) if a+p else 0 for h, a, p in zip(hits, actual, predicted)]
    expected = scores[name]
    errors = sum(actual) - sum(hits)
    assert int(expected["false_negatives_ovr_sum"]) == errors
    assert int(expected["false_positives_ovr_sum"]) == errors
    for measure, score in [
        ("accuracy", sum(hits) / sum(actual)),
        ("balanced_accuracy", sum(recalls) / len(recalls)),
        ("macro_f1", sum(f1) / len(f1)),
    ]:
        assert isclose(float(expected[measure]), score, abs_tol=1e-12), (name, measure)
    print(f"{name}: {errors} errors, {len(recalls)} represented labels, {len(f1)} macro F1 labels")


# Reconcile the new folds independently from the original single-split run.
import statistics


cv = folder / "cross-validation"
def records(filename):
    with (cv / filename).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))

bundle = json.loads((cv / "matrices.json").read_text(encoding="utf-8"))
assert len(bundle["runs"]) == 40
y = bundle["labels"]
ix = y.index("normal.")
folds = {(t["variant"], t["fold"], t["model"]): t for t in records("folds.csv")}
counts = {(t["variant"], t["fold"], t["label"]): t for t in records("classes.csv")}
assert len(folds) == 40 and len(counts) == 190
seen = set()
for run in bundle["runs"]:
    kind, fold, name = run["variant"], str(run["fold"]), run["model"]
    key = kind, fold, name
    assert key not in seen
    seen.add(key)
    recorded = folds[key]
    matrix = run["matrix"]
    assert all(len(row) == len(y) and min(row) >= 0 for row in matrix)
    actual = list(map(sum, matrix))
    assert actual == [int(counts[kind, fold, label]["test"]) for label in y]
    predicted = list(map(sum, zip(*matrix)))
    hits = [row[i] for i, row in enumerate(matrix)]
    err = sum(actual) - sum(hits)
    miss = sum(row[ix] for i, row in enumerate(matrix) if i != ix)
    false = sum(n for j, n in enumerate(matrix[ix]) if j != ix)
    f1 = [2*h/(a+p) if a+p else 0 for h, a, p in zip(hits, actual, predicted)]
    for column, number in {
        "test_rows": sum(actual), "represented": sum(bool(a) for a in actual),
        "errors": err, "missed_attacks": miss, "false_alarms": false,
        "wrong_attack_label": err - miss - false,
        "accuracy": sum(hits) / sum(actual),
        "balanced_accuracy": statistics.mean(h/a for a, h in zip(actual, hits) if a),
        "macro_f1": statistics.mean(f1)
    }.items():
        assert abs(number - float(recorded[column])) < 1e-9, (key, column)
summary = records("summary.csv")
assert len(summary) == 8
for row in summary:
    kind, model = row["variant"], row["model"]
    group = [folds[kind, str(i), model] for i in range(1, 6)]
    assert sum(int(f["test_rows"]) for f in group) == {"sample":62516, "unique":22463}[kind]
    for measure in ("accuracy", "balanced_accuracy", "macro_f1"):
        values = [float(f[measure]) for f in group]
        assert abs(statistics.mean(values)-float(row[measure+"_mean"])) < 2e-9
        assert abs(statistics.stdev(values)-float(row[measure+"_sd"])) < 2e-9
    for metric in ("errors", "missed_attacks", "false_alarms", "wrong_attack_label"):
        assert sum(int(f[metric]) for f in group) == int(row[metric])
    print(f"{kind:6}   {model:20}   macro F1 {float(row['macro_f1_mean']):.4f}"
          f"   misses {int(row['missed_attacks']):3}   false {int(row['false_alarms']):3}")
print("Verified all 40 matrices, their test supports and eight aggregate rows.")
