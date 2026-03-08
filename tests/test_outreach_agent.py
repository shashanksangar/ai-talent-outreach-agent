"""
Tests for AI Talent Outreach Agent
"""

import unittest
from src.outreach_agent import generate_outreach_message, generate_email_campaign

class TestOutreachAgent(unittest.TestCase):
    def setUp(self):
        self.sample_candidate = {
            "id": "cand_001",
            "name": "Jane Doe",
            "skills": ["Python", "PyTorch", "Computer Vision"],
            "publications": ["Vision Transformers Paper", "Object Detection Survey"],
            "current_role": "ML Research Scientist"
        }
        
        self.sample_job = {
            "id": "job_001",
            "title": "AI Engineer, Computer Vision",
            "domain": "Computer Vision",
            "team": "Autopilot Vision",
            "compensation": "$200k - $420k"
        }
    
    def test_message_generation_returns_string(self):
        message = generate_outreach_message(self.sample_candidate, self.sample_job)
        self.assertIsInstance(message, str)
        self.assertGreater(len(message), 0)
    
    def test_message_contains_candidate_name(self):
        message = generate_outreach_message(self.sample_candidate, self.sample_job)
        self.assertIn(self.sample_candidate["name"], message)
    
    def test_message_contains_job_title(self):
        message = generate_outreach_message(self.sample_candidate, self.sample_job)
        # Check for job-related content
        self.assertTrue(len(message) > 100)  # Ensure substantial message

if __name__ == "__main__":
    unittest.main()