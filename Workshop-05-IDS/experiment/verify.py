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

