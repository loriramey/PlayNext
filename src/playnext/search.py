from __future__ import annotations
import pandas as pd
from rapidfuzz import fuzz, process

def suggest_titles(df: pd.DataFrame, query: str, k: int = 12) -> list[tuple[str, int, int]]:
    """
    Returns [(display, game_id, score), ...]
    1) Return ALL case-insensitive exact matches first (with year)
    2) Then fuzzy candidates; boost titles starting with the query
    """
    q = (query or "").strip()
    if not q:
        return []

    # exact matches (case-insensitive)
    exact = df.loc[df["name"].str.casefold() == q.casefold(), ["id", "name", "yearpublished"]]
    exact_out = [ (f'{r.name} ({int(r.yearpublished)})' if pd.notna(r.yearpublished) else r.name, int(r.id), 1000)
                  for r in exact.itertuples(index=False) ]

    # fuzzy fallback
    pool = df["name"].tolist()
    matches = process.extract(q, pool, scorer=fuzz.WRatio, limit=k*4)

    def boost(name: str, score: int) -> int:
        return score + (25 if name.lower().startswith(q.lower()) else 0)

    fuzzy_out = []
    seen_ids = {gid for _, gid, _ in exact_out}
    for name, score, idx in matches:
        gid = int(df.iloc[idx]["id"])
        if gid in seen_ids:  # skip duplicates from exact set
            continue
        score = boost(name, score)
        year = df.iloc[idx].get("yearpublished")
        disp = f"{name} ({int(year)})" if pd.notna(year) else name
        fuzzy_out.append((disp, gid, score))

    out = exact_out + sorted(fuzzy_out, key=lambda x: x[2], reverse=True)
    return out[:k]
