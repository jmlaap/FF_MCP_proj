# client/schema.py
from pydantic import BaseModel
from typing import List, Literal

class InjuryToolInput(BaseModel):
    leagues: List[Literal["nba","nfl","mlb"]]
    teams: List[str]
