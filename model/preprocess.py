import pandas as pd


def clean_features(df: pd.DataFrame) -> pd.DataFrame:
    """Same cleaning steps as the notebook (features only)."""
    df = df.copy()                                        # never change the caller's DataFrame
    df = df.drop(columns="customerID", errors="ignore")   # identifier, no predictive value
    # blank TotalCharges belong to customers with tenure = 0 (not billed yet) -> 0
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
    # the model was trained on "0"/"1" strings, so int() first avoids "1.0"
    df["SeniorCitizen"] = df["SeniorCitizen"].astype(int).astype(str)
    return df