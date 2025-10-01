<!-- docs/architecture.md -->
# Architecture (v1.5)
- `src/playnext`: package with stable API surface for search & recommend
- `pipelines/`: data ingest and artifact building
- `artifacts/`: local cache (gitignored)



High-level overview of your repo. Explains the separation:
src/playnext: runtime package (search, recommend, filters)
pipelines/: data ingest + artifact building
artifacts/: cache files not checked into git
This is the “map of the house.”