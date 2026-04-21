#!/usr/bin/env python3
"""
Crypto Allocation Scout - Hermes Agent Skill

Monitors crypto projects for real contribution opportunities.
Analyzes testnets, bounties, GitHub issues, compute runs, and more.
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict

@dataclass
class Opportunity:
    project: str
    type: str  # compute, testnet, bounty, docs, governance, etc.
    title: str
    description: str
    difficulty: str  # easy, medium, hard
    time_estimate: str
    reward_type: str  # tokens, points, reputation, none
    reward_amount: Optional[str]
    source_url: str
    source_type: str  # discord, twitter, github, docs, forum
    legitimacy_score: float  # 0-1
    risk_notes: List[str]
    deadline: Optional[str]
    date_found: str

class CryptoAllocationScout:
    """Main skill class for monitoring contribution opportunities."""
    
    def __init__(self, context: Dict = None):
        self.context = context or {}
        self.learning_data = self._load_learning_data()
        self.monitored_projects = self._load_project_list()
    
    def _load_learning_data(self) -> Dict:
        """Load previous successful findings for pattern recognition."""
        path = os.path.expanduser("~/.hermes/skills/crypto-allocation-scout/learning.json")
        if os.path.exists(path):
            with open(path) as f:
                return json.load(f)
        return {"successful_opportunities": [], "patterns": {}}
    
    def _load_project_list(self) -> List[str]:
        """Load list of projects to monitor."""
        # Check context files first
        for filename in ["project-watchlist.json", "monitored-projects.json"]:
            path = os.path.join(self.context.get("workspace", "."), filename)
            if os.path.exists(path):
                with open(path) as f:
                    data = json.load(f)
                    return data.get("projects", [])
        return []
    
    def monitor_project(self, project_name: str, sources: List[str] = None) -> Dict:
        """
        Monitor a specific project for contribution opportunities.
        
        Args:
            project_name: Name of the project to monitor
            sources: List of sources to check (discord, twitter, github, docs, forum)
        
        Returns:
            Dictionary with opportunities, summary, and metadata
        """
        if sources is None:
            sources = ["twitter", "discord", "github", "docs", "forum"]
        
        opportunities = []
        errors = []
        
        # This is where Hermes Agent would use its tools to fetch data
        # For now, return structure showing what would happen
        
        return {
            "project": project_name,
            "sources_checked": sources,
            "opportunities": opportunities,
            "errors": errors,
            "timestamp": datetime.now().isoformat(),
            "next_check": (datetime.now() + timedelta(hours=24)).isoformat()
        }
    
    def analyze_opportunity(self, opportunity: Dict) -> Dict:
        """
        Analyze if an opportunity is legitimate and valuable.
        
        Returns analysis with:
        - legitimacy_score: 0-1
        - risk_level: low/medium/high
        - risk_notes: List of concerns
        - recommendation: pursue/ignore/investigate
        """
        risk_notes = []
        legitimacy_score = 0.5
        
        # Analyze based on source
        source_type = opportunity.get("source_type", "unknown")
        source_url = opportunity.get("source_url", "")
        
        if source_type == "discord":
            if "official" in source_url.lower():
                legitimacy_score += 0.2
            else:
                risk_notes.append("Unofficial Discord server")
        
        if source_type == "twitter":
            if opportunity.get("verified_account", False):
                legitimacy_score += 0.2
            else:
                risk_notes.append("Unverified Twitter account")
        
        # Check for red flags
        description = opportunity.get("description", "")
        red_flags = [
            "guaranteed returns", "risk-free", "100x", "get rich",
            "send funds", "private key", "seeding", "early access fee"
        ]
        
        for flag in red_flags:
            if flag.lower() in description.lower():
                risk_notes.append(f"Red flag: '{flag}'")
                legitimacy_score -= 0.3
        
        # Cap score
        legitimacy_score = max(0.0, min(1.0, legitimacy_score))
        
        return {
            "legitimacy_score": round(legitimacy_score, 2),
            "risk_level": "high" if legitimacy_score < 0.4 else "medium" if legitimacy_score < 0.7 else "low",
            "risk_notes": risk_notes,
            "recommendation": "pursue" if legitimacy_score > 0.7 else "investigate" if legitimacy_score > 0.4 else "ignore"
        }
    
    def generate_daily_digest(self, date: str = None) -> str:
        """
        Generate formatted daily digest of opportunities.
        
        Output sections:
        - Summary
        - Important changes
        - Actionable tasks
        - Risk notes
        - Source links
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        # This would aggregate findings from all monitored projects
        digest = f"""# Crypto Allocation Scout - Daily Digest
Date: {date}

## Summary
Monitoring {len(self.monitored_projects)} projects for contribution opportunities.

## Actionable Tasks
[Opportunities would be listed here with links]

## Risk Notes
- Always verify through official channels
- Never share private keys or seed phrases
- Beware of unofficial token sales

## Source Links
- Official Discord servers
- Verified Twitter accounts
- GitHub repositories
- Documentation sites
- Governance forums

---
*This digest is generated by Crypto Allocation Scout skill for Hermes Agent*
*Last updated: {datetime.now().isoformat()}*
"""
        return digest
    
    def learn_from_feedback(self, opportunity_id: str, feedback: Dict):
        """
        Learn from user feedback to improve future analysis.
        
        Args:
            opportunity_id: ID of the opportunity
            feedback: Dict with 'was_valuable', 'time_spent', 'rewards_received', etc.
        """
        self.learning_data["successful_opportunities"].append({
            "id": opportunity_id,
            "feedback": feedback,
            "timestamp": datetime.now().isoformat()
        })
        
        # Save learning data
        path = os.path.expanduser("~/.hermes/skills/crypto-allocation-scout/learning.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(self.learning_data, f, indent=2)

# Entry point for Hermes Agent
def main(project_name: str = None, action: str = "monitor", **kwargs):
    """
    Main entry point for Hermes Agent.
    
    Args:
        project_name: Name of project to monitor
        action: "monitor", "analyze", "digest", or "learn"
    """
    scout = CryptoAllocationScout()
    
    if action == "monitor" and project_name:
        return scout.monitor_project(project_name, **kwargs)
    
    elif action == "analyze":
        return scout.analyze_opportunity(kwargs.get("opportunity", {}))
    
    elif action == "digest":
        return scout.generate_daily_digest(**kwargs)
    
    elif action == "learn":
        return scout.learn_from_feedback(
            kwargs.get("opportunity_id"),
            kwargs.get("feedback", {})
        )
    
    return {"error": "Unknown action"}

if __name__ == "__main__":
    import sys
    
    # Parse command line arguments for Hermes Agent
    if len(sys.argv) > 1:
        project = sys.argv[1]
        result = main(project_name=project)
        print(json.dumps(result, indent=2))
    else:
        print("Usage: scout.py <project_name>")
