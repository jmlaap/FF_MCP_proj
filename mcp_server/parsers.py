# mcp_server/parsers.py
from typing import List
from pydantic import BaseModel

class PlayerInjury(BaseModel):
    player: str
    pos: str | None = None
    status: str | None = None
    est_return: str | None = None
    comment: str | None = None

def parse_espn_injuries(payload) -> List[PlayerInjury]:
    """
    ESPN injuries response shape for team-specific queries returns injuries directly in an "injuries" array
    """
    out: List[PlayerInjury] = []
    
    # Handle team-specific injury queries (returns injuries array directly)
    injuries = payload.get("injuries") or []
    for inj in injuries:
        a = inj.get("athlete", {}) or {}
        
        # Extract return date from details
        details = inj.get("details", {}) or {}
        est = details.get("returnDate") or None
        
        # Extract comment from shortComment or longComment
        comment = inj.get("shortComment") or inj.get("longComment") or None
        
        # Extract status - it's in the nested status object
        status = None
        if inj.get("status") and isinstance(inj["status"], dict):
            status = inj["status"].get("name") or inj["status"].get("abbr")
        else:
            status = inj.get("status")  # fallback to direct status
            
        # Extract position from athlete
        pos = None
        if a.get("position") and isinstance(a["position"], dict):
            pos = a["position"].get("abbreviation")
        
        out.append(PlayerInjury(
            player=a.get("displayName") or a.get("fullName") or "",
            pos=pos,
            status=status,
            est_return=est,
            comment=comment
        ))
    
    # Fallback: handle the old format with teams array (if it exists)
    if not out:
        teams = payload.get("teams") or []
        for t in teams:
            for inj in t.get("injuries", []):
                a = inj.get("athlete", {}) or {}
                s = inj.get("status", {}) or {}
                est = inj.get("expectedReturnDate") or s.get("estimatedReturnDate") or None
                comment = s.get("type", {}).get("description") or s.get("detail") or inj.get("comment") or None
                out.append(PlayerInjury(
                    player=a.get("displayName") or a.get("fullName") or "",
                    pos=(a.get("position", {}) or {}).get("abbreviation"),
                    status=s.get("name") or s.get("abbr") or None,
                    est_return=est,
                    comment=comment
                ))
    
    return out
