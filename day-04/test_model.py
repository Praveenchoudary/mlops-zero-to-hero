"""Quality gate: the pipeline fails if the model is not good enough."""
import json
from pathlib import Path

import joblib

MIN_ACCURACY = 0.90
ART = Path("artifacts")


def test_accuracy_threshold():
    acc = json.loads((ART / "metrics.json").read_text())["accuracy"]
    assert acc >= MIN_ACCURACY, f"accuracy {acc:.3f} < {MIN_ACCURACY}"


def test_model_predicts():
    model = joblib.load(ART / "model.joblib")
    pred = model.predict([[5.1, 3.5, 1.4, 0.2]])
    assert pred.shape == (1,)
