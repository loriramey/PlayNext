from __future__ import annotations
import pandas as pd

def games_by_designer(df: pd.DataFrame, name: str) -> pd.DataFrame:
    return df[df["boardgamedesigner"].fillna("").str.contains(name, case=False, na=False)]
