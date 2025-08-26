# mcp_server/leagues.py
# minimal code/alias maps. You can extend as needed.
from typing import Dict

LEAGUES = {
    "nba": {"injuries_base": "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries"},
    "nfl": {"injuries_base": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries"},
    "mlb": {"injuries_base": "https://site.api.espn.com/apis/site/v2/sports/baseball/mlb/injuries"},
}

# very small alias map to keep this demo tiny; add more as you like:
NBA_ALIASES: Dict[str,str] = {
    "warriors":"GS","gsw":"GS","golden state":"GS",
    "lakers":"LAL","lal":"LAL","los angeles lakers":"LAL",
    "celtics":"BOS","boston":"BOS","boston celtics":"BOS",
    "bulls":"CHI","chicago":"CHI","chicago bulls":"CHI",
    "heat":"MIA","miami":"MIA","miami heat":"MIA",
    "knicks":"NYK","new york":"NYK","new york knicks":"NYK",
    "nets":"BKN","brooklyn":"BKN","brooklyn nets":"BKN",
    "clippers":"LAC","lac":"LAC","los angeles clippers":"LAC",
    "suns":"PHX","phoenix":"PHX","phoenix suns":"PHX",
    "nuggets":"DEN","denver":"DEN","denver nuggets":"DEN",
    "bucks":"MIL","milwaukee":"MIL","milwaukee bucks":"MIL",
    "76ers":"PHI","sixers":"PHI","philadelphia":"PHI","philadelphia 76ers":"PHI",
    "raptors":"TOR","toronto":"TOR","toronto raptors":"TOR",
    "hawks":"ATL","atlanta":"ATL","atlanta hawks":"ATL",
    "hornets":"CHA","charlotte":"CHA","charlotte hornets":"CHA",
    "pistons":"DET","detroit":"DET","detroit pistons":"DET",
    "magic":"ORL","orlando":"ORL","orlando magic":"ORL",
    "pacers":"IND","indiana":"IND","indiana pacers":"IND",
    "cavaliers":"CLE","cavs":"CLE","cleveland":"CLE","cleveland cavaliers":"CLE",
    "timberwolves":"MIN","minnesota":"MIN","minnesota timberwolves":"MIN",
    "pelicans":"NO","new orleans":"NO","new orleans pelicans":"NO",
    "thunder":"OKC","oklahoma city":"OKC","oklahoma city thunder":"OKC",
    "jazz":"UTAH","utah":"UTAH","utah jazz":"UTAH",
    "kings":"SAC","sacramento":"SAC","sacramento kings":"SAC",
    "spurs":"SA","san antonio":"SA","san antonio spurs":"SA",
    "rockets":"HOU","houston":"HOU","houston rockets":"HOU",
    "mavericks":"DAL","dallas":"DAL","dallas mavericks":"DAL",
    "grizzlies":"MEM","memphis":"MEM","memphis grizzlies":"MEM",
    "trail blazers":"POR","blazers":"POR","portland":"POR","portland trail blazers":"POR",
    "wizards":"WAS","washington":"WAS","washington wizards":"WAS",
}
NFL_ALIASES: Dict[str,str] = {
    "49ers":"SF","niners":"SF","san francisco 49ers":"SF",
    "cowboys":"DAL","dallas":"DAL","dallas cowboys":"DAL",
    "patriots":"NE","new england":"NE","new england patriots":"NE",
    "steelers":"PIT","pittsburgh":"PIT","pittsburgh steelers":"PIT",
    "packers":"GB","green bay":"GB","green bay packers":"GB",
    "chiefs":"KC","kansas city":"KC","kansas city chiefs":"KC",
    "ravens":"BAL","baltimore":"BAL","baltimore ravens":"BAL",
    "bills":"BUF","buffalo":"BUF","buffalo bills":"BUF",
    "bengals":"CIN","cincinnati":"CIN","cincinnati bengals":"CIN",
    "eagles":"PHI","philadelphia":"PHI","philadelphia eagles":"PHI",
    "giants":"NYG","new york giants":"NYG",
    "jets":"NYJ","new york jets":"NYJ",
    "dolphins":"MIA","miami":"MIA","miami dolphins":"MIA",
    "broncos":"DEN","denver":"DEN","denver broncos":"DEN",
    "raiders":"LV","las vegas":"LV","oakland":"LV","oakland raiders":"LV",
    "chargers":"LAC","los angeles":"LAC","los angeles chargers":"LAC",
    "rams":"LAR","los angeles rams":"LAR",
    "cardinals":"ARI","arizona":"ARI","arizona cardinals":"ARI",
    "seahawks":"SEA","seattle":"SEA","seattle seahawks":"SEA",
    "falcons":"ATL","atlanta":"ATL","atlanta falcons":"ATL",
    "panthers":"CAR","carolina":"CAR","carolina panthers":"CAR",
    "saints":"NO","new orleans":"NO","new orleans saints":"NO",
    "buccaneers":"TB","tampa bay":"TB","tampa bay buccaneers":"TB",
    "bears":"CHI","chicago":"CHI","chicago bears":"CHI",
    "lions":"DET","detroit":"DET","detroit lions":"DET",
    "vikings":"MIN","minnesota":"MIN","minnesota vikings":"MIN",
    "browns":"CLE","cleveland":"CLE","cleveland browns":"CLE",
    "texans":"HOU","houston":"HOU","houston texans":"HOU",
    "colts":"IND","indiana":"IND","indianapolis":"IND","indianapolis colts":"IND",
    "jaguars":"JAX","jacksonville":"JAX","jacksonville jaguars":"JAX",
    "titans":"TEN","tennessee":"TEN","tennessee titans":"TEN",
    "commanders":"WAS","washington":"WAS","washington commanders":"WAS",
}
MLB_ALIASES: Dict[str,str] = {
    "yankees":"NYY","nyy":"NYY","new york yankees":"NYY",
    "dodgers":"LAD","lad":"LAD","los angeles dodgers":"LAD",
    "red sox":"BOS","boston":"BOS","boston red sox":"BOS",
    "giants":"SF","san francisco":"SF","san francisco giants":"SF",
    "cubs":"CHC","chicago cubs":"CHC",
    "white sox":"CWS","chicago white sox":"CWS",
    "mets":"NYM","new york mets":"NYM",
    "braves":"ATL","atlanta":"ATL","atlanta braves":"ATL",
    "astros":"HOU","houston":"HOU","houston astros":"HOU",
    "cardinals":"STL","st louis":"STL","st. louis":"STL","st louis cardinals":"STL",
    "angels":"LAA","los angeles angels":"LAA",
    "rangers":"TEX","texas":"TEX","texas rangers":"TEX",
    "mariners":"SEA","seattle":"SEA","seattle mariners":"SEA",
    "athletics":"OAK","oakland":"OAK","oakland athletics":"OAK",
    "orioles":"BAL","baltimore":"BAL","baltimore orioles":"BAL",
    "blue jays":"TOR","toronto":"TOR","toronto blue jays":"TOR",
    "tigers":"DET","detroit":"DET","detroit tigers":"DET",
    "twins":"MIN","minnesota":"MIN","minnesota twins":"MIN",
    "royals":"KC","kansas city":"KC","kansas city royals":"KC",
    "guardians":"CLE","cleveland":"CLE","cleveland guardians":"CLE",
    "brewers":"MIL","milwaukee":"MIL","milwaukee brewers":"MIL",
    "pirates":"PIT","pittsburgh":"PIT","pittsburgh pirates":"PIT",
    "rockies":"COL","colorado":"COL","colorado rockies":"COL",
    "padres":"SD","san diego":"SD","san diego padres":"SD",
    "diamondbacks":"ARI","arizona":"ARI","arizona diamondbacks":"ARI",
    "marlins":"MIA","miami":"MIA","miami marlins":"MIA",
    "nationals":"WSH","washington":"WSH","washington nationals":"WSH",
    "phillies":"PHI","philadelphia":"PHI","philadelphia phillies":"PHI",
    "reds":"CIN","cincinnati":"CIN","cincinnati reds":"CIN",
}

ALIASES = {"nba":NBA_ALIASES,"nfl":NFL_ALIASES,"mlb":MLB_ALIASES}

def normalize_team(league: str, user_text: str) -> str | None:
    s = user_text.strip().lower()
    # try alias exact
    if s in ALIASES[league]:
        return ALIASES[league][s]
    # naive fallback: take last word, uppercase (e.g., "san francisco 49ers" -> "49ERS" ❌)
    # For demo purposes, return None if not matched
    return None
