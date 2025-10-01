from __future__ import annotations
import pandas as pd

def name_this_function(game_id: int, sim_df: pd.DataFrame, k: int = 10) -> pd.DataFrame:
    """
    sim_df: long-form table with columns [src_id, dst_id, score]
    Returns top-k rows for the given src_id (excluding self).
    """
    out = sim_df.query("src_id == @game_id and dst_id != @game_id").nlargest(k, "score")
    return out[["dst_id", "score"]].reset_index(drop=True)
