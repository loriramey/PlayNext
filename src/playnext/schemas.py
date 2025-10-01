from dataclasses import dataclass
from typing import Optional, List

@dataclass(frozen=True)
class Game:
    id: int
    name: str
    yearpublished: Optional[int]
    minplayers: Optional[int]
    maxplayers: Optional[int]
    playingtime: Optional[int]
    average: Optional[float]
    bayesaverage: Optional[float]
    mechanics: List[str]
    categories: List[str]
    averageweight: Optional[float]
    thumbnail_image: Optional[str] = None


# src/playnext/schemas.py
from dataclasses import dataclass
from typing import List, Optional, Dict

@dataclass
class GameQuery:
    title: str
    max_results: int = 12
    include_year: bool = True

@dataclass
class TitleHit:
    id: int
    name: str
    yearpublished: Optional[int] = None

@dataclass
class Filters:
    min_players: Optional[int] = None
    max_players: Optional[int] = None
    max_playtime: Optional[int] = None
    min_year: Optional[int] = None
    max_year: Optional[int] = None
    rating_type: str = "average"  # or "bayes"
    min_rating: Optional[float] = None

@dataclass
class RecommendRequest:
    seed_game_id: int
    top_n: int = 10
    filters: Filters = Filters()

@dataclass
class RecommendItem:
    id: int
    name: str
    similarity: float
    yearpublished: Optional[int]
    average: Optional[float]
    bayesaverage: Optional[float]

@dataclass
class RecommendResult:
    seed_game_id: int
    seed_name: str
    items: List[RecommendItem]
