📘 JSON + API Cheat Sheet (PlayNext API)

This is a developer cheat sheet for working with JSON data formats and APIs in your Python backend (FastAPI + Pydantic), and optionally preparing for future frontend integration (e.g. React, Streamlit, etc.).

⸻

🔸 JSON: The Universal API Language

✅ JSON = Lightweight, structured data format
	•	Human-readable
	•	Language-agnostic
	•	Used for all API request/response bodies

✅ JSON ≈ Python, with slight differences:

Concept	Python	JSON
Dict	{"key": "value"}	{ "key": "value" }
List	[1, 2, 3]	[1, 2, 3]
String	'hello' or "hello"	"hello"
Boolean	True / False	true / false
Null	None	null
Trailing comma	Allowed	❌ Not allowed


⸻

🔹 JSON in FastAPI (with Pydantic)

You define structured classes using BaseModel, which FastAPI automatically uses to:
	•	Parse incoming JSON (POST requests)
	•	Validate types and constraints
	•	Serialize responses into JSON

Example: Pydantic schema

from pydantic import BaseModel
from typing import List

class GameRecord(BaseModel):
    id: int
    name: str
    average: float
    tags: List[str]

API endpoint returning this

@app.get("/api/game/{game_id}", response_model=GameRecord)
def get_game_info(game_id: int):
    row = gamedata_df[gamedata_df["id"] == game_id].iloc[0]
    return GameRecord(**row.to_dict())


⸻

🔁 Converting Between Python & JSON

In Python:

import json

d = {"id": 1, "name": "Azul"}
j = json.dumps(d)           # Python dict → JSON string
back = json.loads(j)        # JSON string → Python dict

With Pydantic:

record = GameRecord(id=1, name="Azul", average=8.3, tags=["abstract"])
json_body = record.model_dump_json()
dict_body = record.model_dump()


⸻

🚀 Example JSON Payloads

🔹 Recommendation Request (POST)

{
  "game_id": 224517,
  "filters": {
    "max_players": 4,
    "cooperative_only": true
  }
}

🔹 Game Info Response (GET)

{
  "id": 224517,
  "name": "Brass: Birmingham",
  "average": 8.4,
  "tags": ["economic", "historic"]
}


⸻

🛡️ JSON Tips for Robust APIs
	•	Always define schemas (BaseModel) for clarity and validation.
	•	Use POST when passing structured or complex input.
	•	Use GET when requesting known, cached-safe resources (e.g. by ID).
	•	Avoid null values unless you explicitly allow them in schemas.
	•	Always test using tools like httpie, curl, or httpx.
	•	FastAPI auto-generates /docs (Swagger UI) using your JSON schemas.

⸻

🧠 JSON Is the Bridge
	•	Your backend returns JSON
	•	Your frontend consumes JSON
	•	Your test scripts send JSON
	•	Your storage (e.g. .parquet) often feeds JSON-shaped objects into the API

Design once — reuse everywhere.

⸻

✏️ Pro Tip: Validate JSON Before Sending

Use jsonlint.com or json.loads() to validate JSON payloads before submitting to your API.

⸻

✅ You’re Set Up to:
	•	Build testable, secure, documented API endpoints
	•	Create future frontends (Streamlit, React, etc.)
	•	Pass clean JSON back and forth through every layer

For future v3.0 (custom UI), your JSON schema layer will remain your best ally.

👊