# mcp_server/server.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
from typing import List, Literal
import logging

from .leagues import LEAGUES, normalize_team
from .parsers import parse_espn_injuries, PlayerInjury

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="MCP Injury Server")

class InjuryReq(BaseModel):
    leagues: List[Literal["nba","nfl","mlb"]]
    teams: List[str]  # user strings like ["warriors","gsw","49ers","nyy"]

class TeamInjuries(BaseModel):
    league: str
    team: str
    team_code: str
    injuries: List[PlayerInjury]

@app.post("/tools/get_injuries", response_model=List[TeamInjuries])
async def get_injuries(req: InjuryReq):
    logger.info(f"Received request for leagues: {req.leagues}, teams: {req.teams}")
    out: List[TeamInjuries] = []
    async with httpx.AsyncClient(timeout=20) as client:
        for lg in req.leagues:
            base = LEAGUES[lg]["injuries_base"]
            for t in req.teams:
                code = normalize_team(lg, t)
                if not code:
                    logger.warning(f"Team '{t}' not found in {lg} league")
                    out.append(TeamInjuries(league=lg, team=t, team_code="", injuries=[]))
                    continue
                
                url = f"{base}?team={code}"
                logger.info(f"Fetching injuries for {lg} team {t} ({code}) from {url}")
                
                try:
                    r = await client.get(url)
                    r.raise_for_status()
                    teams_block = r.json()
                    
                    # Debug logging
                    logger.info(f"Raw response for {lg} {t}: {list(teams_block.keys())}")
                    if 'injuries' in teams_block:
                        logger.info(f"Injuries array length: {len(teams_block['injuries'])}")
                        if teams_block['injuries']:
                            logger.info(f"First injury: {teams_block['injuries'][0]}")
                    
                    # Test parser directly
                    logger.info("About to call parse_espn_injuries")
                    injuries = parse_espn_injuries(teams_block)
                    logger.info(f"Parser returned {len(injuries)} injuries")
                    
                    if injuries:
                        logger.info(f"First parsed injury: {injuries[0]}")
                    
                    out.append(TeamInjuries(league=lg, team=t, team_code=code, injuries=injuries))
                    logger.info(f"Added {len(injuries)} injuries for {lg} {t}")
                except httpx.HTTPStatusError as e:
                    logger.error(f"HTTP error for {lg} {t}: {e}")
                    out.append(TeamInjuries(league=lg, team=t, team_code=code, injuries=[]))
                except Exception as e:
                    logger.error(f"Error fetching injuries for {lg} {t}: {e}")
                    logger.exception("Full traceback:")
                    out.append(TeamInjuries(league=lg, team=t, team_code=code, injuries=[]))
    
    logger.info(f"Returning {len(out)} team results")
    return out

# Simple root for health
@app.get("/")
def root():
    return {"ok": True}
