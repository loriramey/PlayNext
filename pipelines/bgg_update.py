"""
Fetch new/updated games from BGG. Stub only.
Plan:
- accept time window
- page through results (20/game per request)
- write to CSV/Parquet in artifacts/


Stateful BGG fetcher (pipelines/bgg_update.py)
Inputs: since_year or “last run” from state/sync_state.json
Pull 20 at a time, paginated; handle XML; polite rate limiting; retries.
Output: new_games.parquet in artifacts/ingest/YYYYMMDD/ - or df?
Deduplicate on id; merge into gamedata.parquet.


"""
def main():
    print("bgg_update: stub")


if __name__ == "__main__":
    main()





