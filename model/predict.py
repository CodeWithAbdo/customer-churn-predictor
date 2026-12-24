from functools import lru_cache
from pathlib import Path
import joblib
import pandas as pd
from model.preprocess import clean_features

MODEL_PATH = Path(__file__).parent / "churn_model.joblib"


@lru_cache(maxsize=1)
def load_artifact():
    """Load the saved model once and reuse it."""
    return joblib.load(MODEL_PATH)


def predict(customer: dict) -> dict:
    """customer: one dict with the 19 feature fields (customerID is not needed)."""
    art = load_artifact()

    missing = set(art["features"]) - set(customer)
    if missing:
        raise ValueError(f"Missing fields: {sorted(missing)}")

    df = clean_features(pd.DataFrame([customer]))
    df = df[art["features"]]                                  # same columns, same order as training

    probability = float(art["model"].predict_proba(df)[0, 1])
    return {
        "probability": probability,
        "flag": probability >= art["threshold"],              # True -> recommended for a retention offer
        "threshold": art["threshold"],
    }