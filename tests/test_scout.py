#!/usr/bin/env python3
"""Tests for Crypto Allocation Scout skill."""

import json
import pytest
from datetime import datetime

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scout import CryptoAllocationScout, Opportunity, main


class TestCryptoAllocationScout:
    """Test cases for the scout skill."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.scout = CryptoAllocationScout()
    
    def test_monitor_project_structure(self):
        """Test that monitor_project returns correct structure."""
        result = self.scout.monitor_project("TestProject")
        
        assert "project" in result
        assert "sources_checked" in result
        assert "opportunities" in result
        assert "timestamp" in result
        assert "next_check" in result
    
    def test_analyze_opportunity_scoring(self):
        """Test opportunity analysis scoring."""
        # Test opportunity with red flags
        suspicious = {
            "description": "Guaranteed 100x returns! Send funds to participate.",
            "source_type": "twitter",
            "source_url": "https://twitter.com/random"
        }
        
        analysis = self.scout.analyze_opportunity(suspicious)
        assert analysis["legitimacy_score"] < 0.5
        assert analysis["recommendation"] == "ignore"
        assert len(analysis["risk_notes"]) > 0
    
    def test_analyze_opportunity_good_source(self):
        """Test analysis with official source."""
        good_opportunity = {
            "description": "Validator program with documentation requirements",
            "source_type": "discord",
            "source_url": "https://discord.gg/monad",
            "verified_account": True
        }
        
        analysis = self.scout.analyze_opportunity(good_opportunity)
        assert analysis["legitimacy_score"] >= 0.4
    
    def test_digest_generation(self):
        """Test daily digest generation."""
        digest = self.scout.generate_daily_digest("2026-04-21")
        
        assert "Crypto Allocation Scout" in digest
        assert "2026-04-21" in digest
        assert "Actionable Tasks" in digest
        assert "Risk Notes" in digest
    
    def test_learn_from_feedback(self, tmpdir):
        """Test learning from user feedback."""
        import os
        
        # Mock learning path
        original_path = os.path.expanduser("~/.hermes/skills/crypto-allocation-scout/learning.json")
        test_path = str(tmpdir / "learning.json")
        
        # Patch the path
        self.scout._load_learning_data = lambda: {"successful_opportunities": [], "patterns": {}}
        
        feedback = {
            "was_valuable": True,
            "time_spent": "10 hours",
            "rewards_received": "500 tokens",
            "would_recommend": True
        }
        
        self.scout.learn_from_feedback("opp-123", feedback)
        assert len(self.scout.learning_data["successful_opportunities"]) == 1


class TestOpportunityDataclass:
    """Test Opportunity data structure."""
    
    def test_opportunity_creation(self):
        """Test creating an Opportunity instance."""
        opp = Opportunity(
            project="TestProject",
            type="testnet",
            title="Public Testnet Phase 2",
            description="Run a node and report bugs",
            difficulty="medium",
            time_estimate="2-4 weeks",
            reward_type="tokens",
            reward_amount="10,000",
            source_url="https://twitter.com/test",
            source_type="twitter",
            legitimacy_score=0.8,
            risk_notes=[],
            deadline="2026-05-01",
            date_found="2026-04-21"
        )
        
        assert opp.project == "TestProject"
        assert opp.legitimacy_score == 0.8
        assert isinstance(asdict(opp), dict)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
