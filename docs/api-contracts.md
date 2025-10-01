<!-- docs/api-contracts.md -->
# API Contracts (internal)
- `search.suggest_titles(query, k) -> [(display, game_id, score)]`
- `recommend.top_k_similar(game_id, sim_df, k) -> DataFrame`




Mini-spec for functions/classes that matter externally.
e.g. search.suggest_titles(query, k) returns [(display, game_id, score)].
When you later expose these as API endpoints, 
you won’t have to dig through code to remember parameter names and return formats.