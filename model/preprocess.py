import pandas as pd

def clean_features(df: pd.DataFrame) -> pd.DataFrame:
    """Same cleaning steps as the notebook (features only)."""
    df = df.copy()                                        
    df = df.drop(columns="customerID", errors="ignore")  
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
    df["SeniorCitizen"] = df["SeniorCitizen"].astype(int).astype(str)
    return df