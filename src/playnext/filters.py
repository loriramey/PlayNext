from __future__ import annotations
import pandas as pd

def filter_catalog(df: pd.DataFrame, *, min_players=None, max_players=None,
                   max_playtime=None, cooperative=None) -> pd.DataFrame:
    out = df
    if min_players is not None:
        out = out[out["maxplayers"] >= min_players]
    if max_players is not None:
        out = out[out["minplayers"] <= max_players]
    if max_playtime is not None:
        out = out[out["playingtime"] <= max_playtime]
    if cooperative is not None:
        out = out[out["Game Type"].eq("Cooperative") if cooperative else out["Game Type"].ne("Cooperative")]
    return out
