"""Week 5. Re-evaluate four intrusion classifiers on the original and unique rows."""
import argparse
import json
import platform
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier
from threadpoolctl import threadpool_limits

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


def fit_fold(train, test, sample, labels, variant, fold, matrices):
    x, y = sample.iloc[:, :41], sample.label.astype(str)
    context = {"variant": variant, "fold": fold}
    categories = ["field_1", "field_2", "field_3"]
    numbers = [c for c in x.columns if c not in categories]
    common = dict(max_depth=24, min_samples_leaf=2, random_state=SEED)
    models = {
        "Decision tree": DecisionTreeClassifier(**common, class_weight="balanced"),
        "Random forest": RandomForestClassifier(
            **common, n_estimators=120, class_weight="balanced_subsample", n_jobs=3),
        "Extra trees": ExtraTreesClassifier(
            **common, n_estimators=120, class_weight="balanced", n_jobs=3),
        "Logistic regression": LogisticRegression(
            max_iter=1000, class_weight="balanced", random_state=SEED),
    }
    for name, model in models.items():
        prep = ColumnTransformer([
            ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numbers),
            ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                                  OneHotEncoder(handle_unknown="ignore")), categories),
        ])
        pipe = make_pipeline(prep, model)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            pipe.fit(x.iloc[train], y.iloc[train])
            pred = pipe.predict(x.iloc[test])
        matrix = confusion_matrix(y.iloc[test], pred, labels=labels)
        matrices.append(dict(**context, model=name, matrix=matrix.tolist()))
        actual = matrix.sum(axis=1)
        predicted = matrix.sum(axis=0)
        hits = matrix.diagonal()
        normal = labels.index("normal.")
        missed = int(predicted[normal] - hits[normal])
        false = int(actual[normal] - hits[normal])
        errors = int(len(test) - hits.sum())
        present = actual > 0
        yield dict(**context, model=name, test_rows=len(test),
                   represented=int(present.sum()), errors=errors,
                   missed_attacks=missed, false_alarms=false,
                   wrong_attack_label=errors-missed-false,
                   accuracy=hits.sum()/len(test),
                   balanced_accuracy=(hits[present]/actual[present]).mean(),
                   macro_f1=(2*hits / np.maximum(actual+predicted, 1)).mean(),
                   fit_warnings=" | ".join(sorted({w.category.__name__ for w in caught})))


def run(data, output):
    labels = sorted(data.label.unique().tolist())
    matrices, results, counts = [], [], []
    output.mkdir(exist_ok=False, parents=True)
    for variant, df in [("sample", data), ("unique", data.drop_duplicates().reset_index(drop=True))]:
        groups = pd.util.hash_pandas_object(df, index=False).to_numpy()
        folds = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
        coverage = np.zeros(len(df), dtype=int)
        for fold, (tr, te) in enumerate(folds.split(df.iloc[:, :41], df.label, groups), 1):
            assert not set(groups[tr]).intersection(groups[te])
            coverage[te] += 1
            a, b = df.label.iloc[tr].value_counts(), df.label.iloc[te].value_counts()
            for label in labels:
                counts.append(dict(variant=variant, fold=fold, label=label,
                                   train=int(a.get(label, 0)), test=int(b.get(label, 0))))
            print(variant, fold, "train", len(tr), "test", len(te), "smurf", b.get("smurf.", 0), flush=True)
            results.extend(fit_fold(tr, te, df, labels, variant, fold, matrices))
        assert (coverage == 1).all()
    scores = pd.DataFrame(results)
    summary = scores.groupby(["variant", "model"], sort=False).agg(
        accuracy_mean=("accuracy", "mean"), accuracy_sd=("accuracy", "std"),
        balanced_accuracy_mean=("balanced_accuracy", "mean"),
        balanced_accuracy_sd=("balanced_accuracy", "std"),
        macro_f1_mean=("macro_f1", "mean"), macro_f1_sd=("macro_f1", "std"),
        errors=("errors", "sum"), missed_attacks=("missed_attacks", "sum"),
        false_alarms=("false_alarms", "sum"), wrong_attack_label=("wrong_attack_label", "sum"))
    for name, table in [("folds", scores), ("classes", pd.DataFrame(counts)),
                        ("summary", summary.reset_index())]:
        table.to_csv(output/(name+".csv"), index=False, float_format="%.9f", lineterminator="\n")
    versions = dict(python=platform.python_version(), pandas=pd.__version__,
                    numpy=np.__version__, scipy=scipy.__version__, sklearn=sklearn.__version__)
    with (output/"matrices.json").open("w", encoding="utf8") as f:
        json.dump(dict(versions=versions, labels=labels, runs=matrices), f, indent=1)
    print(summary.round(4).to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Original ten percent .gz or my saved sample CSV")
    parser.add_argument("--output", type=Path, default=Path("local-run"), help="Fresh results directory")
    args = parser.parse_args()
    with threadpool_limits(limits=2):
        run(read_sample(args.input), args.output)
