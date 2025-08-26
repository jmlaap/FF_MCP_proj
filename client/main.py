# client/main.py
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from client.orchestrator import InjuryAnalysisOrchestrator

if __name__ == "__main__":
    # Initialize the multi-agent system
    orchestrator = InjuryAnalysisOrchestrator()
    
    # Show workflow explanation
    orchestrator.explain_workflow()
    
    # Get user input
    user = input("\n🤖 Ask me about injuries (e.g., 'injuries for warriors, 49ers, yankees in nfl nba mlb'):\n> ")
    
    # Execute the multi-agent analysis workflow
    result = orchestrator.execute_analysis(user)

