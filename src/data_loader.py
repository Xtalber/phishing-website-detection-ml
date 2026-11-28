"""Data loader for AI-Based Phishing Website Detection (UCI PhishingWebsites)."""
from pathlib import Path
import pandas as pd
from sklearn.datasets import fetch_openml


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    ds = fetch_openml(name="PhishingWebsites", version=1, as_frame=True, parser="auto")
    df = ds.frame.copy()
    target_col = ds.target.name if ds.target is not None else df.columns[-1]
    df[target_col] = pd.to_numeric(df[target_col], errors="coerce").apply(lambda v: 1 if v == 1 else 0)
    return df, target_col
