# client/orchestrator.py
from typing import Dict, Any
from .agents import AnalysisAgent, ResearchAgent, ReasoningAgent, PresenterAgent, InjuryContext, ResearchData, ReasoningResult

class InjuryAnalysisOrchestrator:
    """Orchestrates the multi-agent injury analysis system"""
    
    def __init__(self, mcp_url: str = "http://localhost:8000"):
        self.analysis_agent = AnalysisAgent()
        self.research_agent = ResearchAgent(mcp_url)
        self.reasoning_agent = ReasoningAgent()
        self.presenter_agent = PresenterAgent()
        
        print("🤖 Multi-Agent Injury Analysis System Initialized")
        print("=" * 60)
        print("📊 Analysis Agent: User intent and context analysis")
        print("🔍 Research Agent: Data collection and research")
        print("🧠 Reasoning Agent: Intelligent analysis and insights")
        print("📋 Presenter Agent: Results presentation and formatting")
        print("=" * 60)
    
    def execute_analysis(self, user_input: str) -> Dict[str, Any]:
        """Execute the complete multi-agent analysis workflow"""
        print("\n🚀 Starting Multi-Agent Analysis Workflow...")
        print("=" * 60)
        
        # Phase 1: Analysis Agent
        print("\n📊 PHASE 1: Analysis Agent")
        print("-" * 30)
        context = self.analysis_agent.process(user_input)
        
        print(f"   📍 Detected teams: {', '.join(context.mentioned_teams)}")
        print(f"   🏆 Detected leagues: {', '.join(context.mentioned_leagues)}")
        print(f"   📅 Season context: {context.season_context}")
        if context.injury_patterns:
            print(f"   🔍 Injury patterns: {', '.join(context.injury_patterns)}")
        
        # Phase 2: Research Agent
        print("\n🔍 PHASE 2: Research Agent")
        print("-" * 30)
        research_data = self.research_agent.process(context)
        
        print(f"   📡 Gathered data for {len(research_data.injury_data)} teams")
        print(f"   📊 Collected team statistics for {len(research_data.team_stats)} teams")
        print(f"   🌍 Analyzed context for {len(research_data.league_context)} leagues")
        
        # Phase 3: Reasoning Agent
        print("\n🧠 PHASE 3: Reasoning Agent")
        print("-" * 30)
        reasoning_result = self.reasoning_agent.process(context, research_data)
        
        print(f"   💡 Generated {len(reasoning_result.insights)} insights")
        print(f"   🎯 Created {len(reasoning_result.recommendations)} recommendations")
        print(f"   ⚠️  Risk assessment: {reasoning_result.risk_assessment['overall_risk']}")
        
        # Phase 4: Presenter Agent
        print("\n📋 PHASE 4: Presenter Agent")
        print("-" * 30)
        self.presenter_agent.process(context, research_data, reasoning_result)
        
        # Workflow complete
        print("\n" + "=" * 60)
        print("✅ Multi-Agent Analysis Workflow Complete!")
        print("=" * 60)
        
        return {
            "context": context,
            "research_data": research_data,
            "reasoning_result": reasoning_result,
            "workflow_status": "completed"
        }
    
    def get_agent_status(self) -> Dict[str, str]:
        """Get status of all agents"""
        return {
            "analysis_agent": "ready",
            "research_agent": "ready", 
            "reasoning_agent": "ready",
            "presenter_agent": "ready"
        }
    
    def explain_workflow(self):
        """Explain the multi-agent workflow"""
        print("\n🔍 MULTI-AGENT WORKFLOW EXPLANATION")
        print("=" * 50)
        print("1. 📊 ANALYSIS AGENT:")
        print("   • Analyzes user intent and natural language")
        print("   • Detects teams, leagues, and injury patterns")
        print("   • Identifies season context and related teams")
        print("   • Generates intelligent suggestions")
        
        print("\n2. 🔍 RESEARCH AGENT:")
        print("   • Gathers injury data from MCP server")
        print("   • Collects team statistics and performance data")
        print("   • Analyzes league context and trends")
        print("   • Prepares comprehensive dataset for analysis")
        
        print("\n3. 🧠 REASONING AGENT:")
        print("   • Applies intelligent reasoning to injury data")
        print("   • Categorizes injuries by severity and impact")
        print("   • Generates insights and recommendations")
        print("   • Performs risk assessment and pattern analysis")
        
        print("\n4. 📋 PRESENTER AGENT:")
        print("   • Formats and presents results intelligently")
        print("   • Groups injuries by severity with visual indicators")
        print("   • Displays analysis, insights, and recommendations")
        print("   • Provides context and intelligent suggestions")
        
        print("\n🎯 BENEFITS OF MULTI-AGENT ARCHITECTURE:")
        print("   • Specialized expertise in each domain")
        print("   • Modular and maintainable code")
        print("   • Easy to extend with new capabilities")
        print("   • Clear separation of concerns")
        print("   • Scalable and testable components") 