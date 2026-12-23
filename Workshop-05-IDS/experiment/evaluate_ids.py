"""Recreate my W05 grouped evaluation from KDD Cup 1999 data. No network access."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

SEED = 62516
N = 62516


def read_sample(path):
    if path.suffix == ".gz":
        raw = pd.read_csv(path, header=None, low_memory=False)
        if raw.shape != (494021, 42):
            raise ValueError("Expected the original KDD Cup 1999 ten percent file.")
        indices = np.random.RandomState(SEED).choice(len(raw), N, replace=True)
        sample = raw.iloc[indices].reset_index(drop=True)
    else:
        sample = pd.read_csv(path, float_precision="round_trip").drop(columns=["source_row_id"], errors="ignore")
    if sample.shape != (N, 42) or sample.iloc[:, -1].nunique() != 19:
        raise ValueError("Check sample dimensions and class count.")
    sample.columns = [f"field_{i}" for i in range(41)] + ["label"]
    return sample


def evaluate(sample):
    x, y = sample.iloc[:, :41], sample.label.astype(str)
    groups = pd.util.hash_pandas_object(sample, index=False).to_numpy()
    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    train, test = next(splitter.split(x, y, groups))
    if set(groups[train]).intersection(groups[test]):
        raise ValueError("Identical labelled rows crossed the split.")
    print(f"Train {len(train)} | test {len(test)} | overlapping groups 0")
    categories = ["field_1", "field_2", "field_3"]
    numbers = [c for c in x.columns if c not in categories]
    common = dict(max_depth=24, min_samples_leaf=2, random_state=SEED)
    models = {
        "Decision tree": DecisionTreeClassifier(**common, class_weight="balanced"),
        "Random forest": RandomForestClassifier(
            **common, n_estimators=120, class_weight="balanced_subsample", n_jobs=2),
        "Extra trees": ExtraTreesClassifier(
            **common, n_estimators=120, class_weight="balanced", n_jobs=2),
        "Logistic regression": LogisticRegression(
            max_iter=1000, class_weight="balanced", random_state=SEED),
    }
    rows = []
    for name, model in models.items():
        prep = ColumnTransformer([
            ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numbers),
            ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                                  OneHotEncoder(handle_unknown="ignore")), categories),
        ])
        pipeline = make_pipeline(prep, model)
        pipeline.fit(x.iloc[train], y.iloc[train])
        predicted = pipeline.predict(x.iloc[test])
        actual = y.iloc[test]
        rows.append(dict(model=name, errors=int((actual != predicted).sum()),
                         accuracy=accuracy_score(actual, predicted),
                         balanced_accuracy=balanced_accuracy_score(actual, predicted),
                         macro_f1=f1_score(actual, predicted, labels=sorted(y.unique()),
                                           average="macro", zero_division=0)))
    return pd.DataFrame(rows).round(4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Original ten percent .gz or my saved sample CSV")
    results = evaluate(read_sample(parser.parse_args().input))
    print(results.to_string(index=False))
