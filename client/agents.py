# client/agents.py
from typing import Dict, Any, List
from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class InjuryContext:
    """Context for injury analysis and reasoning"""
    user_intent: str
    mentioned_teams: List[str]
    mentioned_leagues: List[str]
    season_context: str
    injury_patterns: List[str]
    related_teams: List[str]
    suggestions: List[str]

@dataclass
class ResearchData:
    """Data gathered from research phase"""
    injury_data: List[Dict]
    team_stats: Dict[str, Any]
    league_context: Dict[str, Any]

@dataclass
class ReasoningResult:
    """Results from reasoning phase"""
    summary: Dict[str, Any]
    insights: List[str]
    recommendations: List[str]
    related_analysis: List[str]
    risk_assessment: Dict[str, Any]

class BaseAgent(ABC):
    """Base class for all agents"""
    
    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def process(self, *args, **kwargs):
        pass
    
    def log(self, message: str):
        print(f"[{self.name}] {message}")

class AnalysisAgent(BaseAgent):
    """Agent responsible for analyzing user intent and context"""
    
    def __init__(self):
        super().__init__("Analysis Agent")
        self.nba_teams = [
            "lakers", "warriors", "celtics", "bulls", "heat", "knicks", "nets", "clippers", "suns", "nuggets",
            "bucks", "76ers", "raptors", "hawks", "hornets", "pistons", "magic", "paciers", "cavaliers", "timberwolves",
            "pelicans", "thunder", "jazz", "kings", "spurs", "rockets", "mavericks", "grizzlies", "trail blazers", "wizards"
        ]
        self.nfl_teams = [
            "49ers", "cowboys", "patriots", "steelers", "packers", "chiefs", "ravens", "bills", "bengals", "eagles",
            "giants", "jets", "dolphins", "broncos", "raiders", "chargers", "rams", "cardinals", "seahawks", "falcons",
            "panthers", "saints", "buccaneers", "bears", "lions", "vikings", "browns", "texans", "colts", "jaguars",
            "titans", "commanders"
        ]
        self.mlb_teams = [
            "yankees", "red sox", "dodgers", "giants", "cubs", "white sox", "mets", "braves", "astros", "cardinals",
            "angels", "rangers", "mariners", "athletics", "orioles", "blue jays", "tigers", "twins", "royals", "indians",
            "guardians", "brewers", "pirates", "rockies", "padres", "diamondbacks", "marlins", "nationals", "phillies", "reds"
        ]
        
        # Team rivalries and related teams for intelligent suggestions
        self.team_relationships = {
            "lakers": ["clippers", "warriors", "suns", "kings"],
            "warriors": ["lakers", "kings", "suns", "clippers"],
            "celtics": ["76ers", "knicks", "nets", "heat"],
            "49ers": ["cowboys", "seahawks", "rams", "cardinals"],
            "yankees": ["red sox", "mets", "blue jays", "orioles"],
            "dodgers": ["giants", "padres", "diamondbacks", "rockies"]
        }
    
    def process(self, user_input: str) -> InjuryContext:
        """Analyze user input to understand intent and context"""
        self.log("Starting user intent analysis...")
        
        txt = user_input.lower()
        
        # Extract leagues
        leagues = [lg for lg in ["nba", "nfl", "mlb"] if lg in txt] or ["nba", "nfl", "mlb"]
        
        # Extract teams with intelligent parsing
        teams = self._extract_teams_intelligently(txt, leagues)
        
        # Analyze season context
        season_context = self._analyze_season_context(txt)
        
        # Detect injury patterns
        injury_patterns = self._detect_injury_patterns(txt)
        
        # Find related teams for suggestions
        related_teams = self._find_related_teams(teams)
        
        # Generate intelligent suggestions
        suggestions = self._generate_suggestions(txt, teams, leagues, injury_patterns)
        
        context = InjuryContext(
            user_intent=user_input,
            mentioned_teams=teams,
            mentioned_leagues=leagues,
            season_context=season_context,
            injury_patterns=injury_patterns,
            related_teams=related_teams,
            suggestions=suggestions
        )
        
        self.log(f"Analysis complete: {len(teams)} teams, {len(leagues)} leagues, {len(injury_patterns)} patterns")
        return context
    
    def _extract_teams_intelligently(self, txt: str, leagues: List[str]) -> List[str]:
        """Intelligently extract teams based on context and leagues"""
        teams = []
        
        # First try to extract teams from "for" clause
        if "for" in txt:
            tail = txt.split("for", 1)[1]
            # Remove league specifications from team names
            for league in ["nba", "nfl", "mlb"]:
                tail = tail.replace(f" in {league}", "").replace(f" {league}", "")
            teams = [t.strip(" .") for t in tail.replace("and", ",").split(",") if t.strip()]
        
        # If no teams found with "for", look for team names in the input
        if not teams:
            # Prioritize teams from mentioned leagues
            for league in leagues:
                if league == "nba":
                    league_teams = self.nba_teams
                elif league == "nfl":
                    league_teams = self.nfl_teams
                elif league == "mlb":
                    league_teams = self.mlb_teams
                else:
                    continue
                
                for team in league_teams:
                    if team in txt:
                        teams.append(team)
        
        # If still no teams found, use defaults
        if not teams:
            teams = ["lakers", "packers", "mariners"]
        
        return teams
    
    def _analyze_season_context(self, txt: str) -> str:
        """Analyze the season context from user input"""
        if any(word in txt for word in ["preseason", "pre-season", "summer league"]):
            return "preseason"
        elif any(word in txt for word in ["playoffs", "postseason", "championship"]):
            return "playoffs"
        elif any(word in txt for word in ["regular season", "season"]):
            return "regular_season"
        else:
            return "current"  # Default to current season
    
    def _detect_injury_patterns(self, txt: str) -> List[str]:
        """Detect patterns in injury requests"""
        patterns = []
        
        if any(word in txt for word in ["star", "star player", "key player"]):
            patterns.append("star_players")
        if any(word in txt for word in ["rookie", "new player", "draft"]):
            patterns.append("rookies")
        if any(word in txt for word in ["veteran", "old", "experienced"]):
            patterns.append("veterans")
        if any(word in txt for word in ["long term", "season ending", "serious"]):
            patterns.append("long_term_injuries")
        if any(word in txt for word in ["day to day", "questionable", "probable"]):
            patterns.append("short_term_injuries")
        
        return patterns
    
    def _find_related_teams(self, teams: List[str]) -> List[str]:
        """Find teams related to the mentioned teams"""
        related = []
        for team in teams:
            if team in self.team_relationships:
                related.extend(self.team_relationships[team])
        return list(set(related))  # Remove duplicates
    
    def _generate_suggestions(self, txt: str, teams: List[str], leagues: List[str], patterns: List[str]) -> List[str]:
        """Generate intelligent suggestions based on context"""
        suggestions = []
        
        # Suggest related teams if only one team mentioned
        if len(teams) == 1 and teams[0] in self.team_relationships:
            suggestions.append(f"Consider checking {', '.join(self.team_relationships[teams[0]][:2])} for comparison")
        
        # Suggest cross-league analysis if multiple leagues
        if len(leagues) > 1:
            suggestions.append("You're checking multiple leagues - consider injury trends across sports")
        
        # Suggest pattern-specific analysis
        if "star_players" in patterns:
            suggestions.append("Focus on impact of star player injuries on team performance")
        if "long_term_injuries" in patterns:
            suggestions.append("Long-term injuries may affect playoff chances and team strategy")
        
        # Suggest time-based analysis
        if "preseason" in txt:
            suggestions.append("Preseason injuries often affect roster decisions and depth")
        
        return suggestions

class ResearchAgent(BaseAgent):
    """Agent responsible for gathering data and research"""
    
    def __init__(self, mcp_url: str):
        super().__init__("Research Agent")
        self.mcp_url = mcp_url
    
    def process(self, context: InjuryContext) -> ResearchData:
        """Gather injury data and additional research"""
        self.log("Starting data collection and research...")
        
        # Gather injury data
        injury_data = self._gather_injury_data(context.mentioned_leagues, context.mentioned_teams)
        
        # Gather team statistics and context
        team_stats = self._gather_team_stats(context.mentioned_teams, context.mentioned_leagues)
        
        # Gather league context
        league_context = self._gather_league_context(context.mentioned_leagues, context.season_context)
        
        research_data = ResearchData(
            injury_data=injury_data,
            team_stats=team_stats,
            league_context=league_context
        )
        
        self.log(f"Research complete: {len(injury_data)} teams, {len(team_stats)} team stats")
        return research_data
    
    def _gather_injury_data(self, leagues: List[str], teams: List[str]) -> List[Dict]:
        """Gather injury data from MCP server"""
        import requests
        
        try:
            r = requests.post(f"{self.mcp_url}/tools/get_injuries", 
                            json={"leagues": leagues, "teams": teams}, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            self.log(f"Error gathering injury data: {e}")
            return []
    
    def _gather_team_stats(self, teams: List[str], leagues: List[str]) -> Dict[str, Any]:
        """Gather team statistics and performance data"""
        # This could be expanded to gather team records, standings, etc.
        stats = {}
        for team in teams:
            stats[team] = {
                "league": next((lg for lg in leagues if team in self._get_teams_for_league(lg)), "unknown"),
                "injury_count": 0,  # Will be populated later
                "performance_impact": "unknown"
            }
        return stats
    
    def _gather_league_context(self, leagues: List[str], season_context: str) -> Dict[str, Any]:
        """Gather league-specific context and information"""
        context = {}
        for league in leagues:
            context[league] = {
                "season_stage": season_context,
                "injury_trends": "analyzing...",
                "key_players_impacted": []
            }
        return context
    
    def _get_teams_for_league(self, league: str) -> List[str]:
        """Get teams for a specific league"""
        if league == "nba":
            return ["lakers", "warriors", "celtics", "bulls", "heat", "knicks", "nets", "clippers", "suns", "nuggets"]
        elif league == "nfl":
            return ["49ers", "cowboys", "patriots", "steelers", "packers", "chiefs", "ravens", "bills", "bengals", "eagles"]
        elif league == "mlb":
            return ["yankees", "red sox", "dodgers", "giants", "cubs", "white sox", "mets", "braves", "astros", "cardinals"]
        return []

class ReasoningAgent(BaseAgent):
    """Agent responsible for applying intelligent reasoning and analysis"""
    
    def __init__(self):
        super().__init__("Reasoning Agent")
    
    def process(self, context: InjuryContext, research_data: ResearchData) -> ReasoningResult:
        """Apply intelligent reasoning to injury data"""
        self.log("Starting intelligent reasoning and analysis...")
        
        analysis = {
            "summary": {},
            "insights": [],
            "recommendations": [],
            "related_analysis": [],
            "risk_assessment": {}
        }
        
        # Analyze injury patterns
        total_injuries = sum(len(team.get("injuries", [])) for team in research_data.injury_data)
        analysis["summary"]["total_injuries"] = total_injuries
        
        # Categorize injuries by severity
        day_to_day = 0
        out_indefinitely = 0
        season_ending = 0
        
        for team in research_data.injury_data:
            for injury in team.get("injuries", []):
                status = injury.get("status", "").lower()
                if "day-to-day" in status or "questionable" in status:
                    day_to_day += 1
                elif "out" in status or "indefinitely" in status:
                    out_indefinitely += 1
                elif "season" in status or "long term" in status:
                    season_ending += 1
        
        analysis["summary"]["day_to_day"] = day_to_day
        analysis["summary"]["out_indefinitely"] = out_indefinitely
        analysis["summary"]["season_ending"] = season_ending
        
        # Generate insights
        if day_to_day > total_injuries * 0.7:
            analysis["insights"].append("Most injuries are short-term, suggesting good recovery prospects")
        
        if season_ending > 0:
            analysis["insights"].append(f"{season_ending} season-ending injuries detected - significant impact on team depth")
        
        # Generate recommendations
        if total_injuries > 5:
            analysis["recommendations"].append("High injury count - consider checking team depth charts")
        
        if context.related_teams:
            analysis["recommendations"].append(f"Consider comparing with related teams: {', '.join(context.related_teams[:3])}")
        
        # Risk assessment
        analysis["risk_assessment"] = self._assess_risk(day_to_day, out_indefinitely, season_ending, context)
        
        # Generate related analysis
        analysis["related_analysis"] = self._generate_related_analysis(context, research_data)
        
        result = ReasoningResult(
            summary=analysis["summary"],
            insights=analysis["insights"],
            recommendations=analysis["recommendations"],
            related_analysis=analysis["related_analysis"],
            risk_assessment=analysis["risk_assessment"]
        )
        
        self.log(f"Reasoning complete: {len(analysis['insights'])} insights, {len(analysis['recommendations'])} recommendations")
        return result
    
    def _assess_risk(self, day_to_day: int, out_indefinitely: int, season_ending: int, context: InjuryContext) -> Dict[str, Any]:
        """Assess risk levels based on injury patterns"""
        total = day_to_day + out_indefinitely + season_ending
        
        if total == 0:
            return {"overall_risk": "low", "description": "No injuries detected"}
        
        # Calculate risk scores
        short_term_risk = day_to_day / total if total > 0 else 0
        long_term_risk = (out_indefinitely + season_ending) / total if total > 0 else 0
        
        if long_term_risk > 0.5:
            overall_risk = "high"
        elif long_term_risk > 0.2:
            overall_risk = "medium"
        else:
            overall_risk = "low"
        
        return {
            "overall_risk": overall_risk,
            "short_term_risk": short_term_risk,
            "long_term_risk": long_term_risk,
            "description": f"Risk assessment based on {total} total injuries"
        }
    
    def _generate_related_analysis(self, context: InjuryContext, research_data: ResearchData) -> List[str]:
        """Generate related analysis suggestions"""
        analysis = []
        
        if context.season_context == "preseason":
            analysis.append("Preseason injury patterns may indicate training intensity or conditioning issues")
        
        if len(context.mentioned_leagues) > 1:
            analysis.append("Cross-league injury trends could reveal sport-specific risk factors")
        
        if context.injury_patterns:
            analysis.append(f"Pattern analysis: {', '.join(context.injury_patterns)} injuries require special attention")
        
        return analysis

class PresenterAgent(BaseAgent):
    """Agent responsible for presenting results and insights"""
    
    def __init__(self):
        super().__init__("Presenter Agent")
    
    def process(self, context: InjuryContext, research_data: ResearchData, reasoning_result: ReasoningResult):
        """Present comprehensive results with intelligent formatting"""
        self.log("Starting comprehensive presentation...")
        
        # Display injury data with intelligent categorization
        self._present_injury_data(research_data.injury_data)
        
        # Display intelligent analysis
        self._present_analysis(reasoning_result)
        
        # Display context and suggestions
        self._present_context_and_suggestions(context, reasoning_result)
        
        self.log("Presentation complete")
    
    def _present_injury_data(self, injury_data: List[Dict]):
        """Present injury data with intelligent formatting"""
        print("\n📋 INJURY DATA PRESENTATION")
        print("=" * 50)
        
        for item in injury_data:
            print(f"\n[{item['league'].upper()}] {item['team']} ({item.get('team_code','')})")
            if not item["injuries"]:
                print("  No injuries found or team not recognized.")
                continue
            
            # Group injuries by severity
            day_to_day = []
            out_indefinitely = []
            season_ending = []
            
            for p in item["injuries"]:
                status = p.get('status', '').lower()
                if "day-to-day" in status or "questionable" in status:
                    day_to_day.append(p)
                elif "out" in status or "indefinitely" in status:
                    out_indefinitely.append(p)
                elif "season" in status or "long term" in status:
                    season_ending.append(p)
                else:
                    day_to_day.append(p)  # Default category
            
            # Display by severity
            if day_to_day:
                print("  🟡 Day-to-Day/Questionable:")
                for p in day_to_day:
                    self._display_injury(p, "    ")
            
            if out_indefinitely:
                print("  🔴 Out Indefinitely:")
                for p in out_indefinitely:
                    self._display_injury(p, "    ")
            
            if season_ending:
                print("  ⚫ Season-Ending:")
                for p in season_ending:
                    self._display_injury(p, "    ")
    
    def _present_analysis(self, reasoning_result: ReasoningResult):
        """Present intelligent analysis results"""
        print("\n" + "=" * 50)
        print("🧠 INTELLIGENT ANALYSIS")
        print("=" * 50)
        
        print(f"📊 Summary: {reasoning_result.summary['total_injuries']} total injuries across all teams")
        print(f"   🟡 Day-to-Day: {reasoning_result.summary['day_to_day']}")
        print(f"   🔴 Out Indefinitely: {reasoning_result.summary['out_indefinitely']}")
        print(f"   ⚫ Season-Ending: {reasoning_result.summary['season_ending']}")
        
        # Risk assessment
        risk = reasoning_result.risk_assessment
        print(f"\n⚠️  Risk Assessment: {risk['overall_risk'].upper()} RISK")
        print(f"   📈 {risk['description']}")
        
        if reasoning_result.insights:
            print("\n💡 Key Insights:")
            for insight in reasoning_result.insights:
                print(f"   • {insight}")
        
        if reasoning_result.recommendations:
            print("\n🎯 Recommendations:")
            for rec in reasoning_result.recommendations:
                print(f"   • {rec}")
        
        if reasoning_result.related_analysis:
            print("\n🔍 Related Analysis:")
            for analysis in reasoning_result.related_analysis:
                print(f"   • {analysis}")
    
    def _present_context_and_suggestions(self, context: InjuryContext, reasoning_result: ReasoningResult):
        """Present context and intelligent suggestions"""
        print("\n" + "=" * 50)
        print("💭 CONTEXT & INTELLIGENT SUGGESTIONS")
        print("=" * 50)
        
        print(f"📅 Season Context: {context.season_context.replace('_', ' ').title()}")
        if context.injury_patterns:
            print(f"🔍 Detected Patterns: {', '.join(context.injury_patterns)}")
        
        if context.suggestions:
            print("\n💭 Intelligent Suggestions:")
            for suggestion in context.suggestions:
                print(f"   • {suggestion}")
        
        if context.related_teams:
            print(f"\n🔗 Related Teams: {', '.join(context.related_teams[:5])}")
    
    def _display_injury(self, injury: Dict, prefix: str = ""):
        """Display a single injury with intelligent formatting"""
        status_emoji = "🟡"  # Default
        status = injury.get('status', '').lower()
        
        if "out" in status or "indefinitely" in status:
            status_emoji = "🔴"
        elif "season" in status or "long term" in status:
            status_emoji = "⚫"
        
        print(
            f"{prefix}{status_emoji} {injury['player']} ({injury.get('pos') or '-'}) — {injury.get('status') or '—'}"
            f"{' • ETD: '+injury['est_return'] if injury.get('est_return') else ''}"
            f"{' • ' + injury['comment'] if injury.get('comment') else ''}"
        ) 