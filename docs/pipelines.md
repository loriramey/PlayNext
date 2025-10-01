<!-- docs/pipelines.md -->
# Pipelines
- `bgg_update.py`: fetch new games (year window, paginated)
- `build_artifacts.py`: recompute similarity (top-50 per game) → Parquet



Describes data maintenance workflows:
bgg_update.py → fetch new/updated games from BGG API.
build_artifacts.py → recompute cosine/top-50 matrices.
Think of it as your runbook for “how do I update the engine every 6 months.”