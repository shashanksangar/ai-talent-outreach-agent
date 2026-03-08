#!/usr/bin/env python3
"""
Interactive CLI for AI Talent Outreach Agent

Menu-driven interface for:
- Generating personalized messages
- Managing outreach campaigns
- Tracking communication
- Previewing templates
"""

import json
import logging
from datetime import datetime
from typing import Dict, List

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class OutreachCLI:
    """Interactive CLI for outreach agent."""
    
    def __init__(self):
        """Initialize CLI."""
        self.last_message = None
        self.campaigns = []
        self.messages = []
    
    def print_header(self, title: str):
        """Print formatted header."""
        print("\n" + "=" * 70)
        print(f"  {title}")
        print("=" * 70 + "\n")
    
    def print_menu(self):
        """Display main menu."""
        self.print_header("AI Talent Outreach Agent - Main Menu")
        print("1. Generate personalized message")
        print("2. Create outreach campaign")
        print("3. View message templates")
        print("4. View last message")
        print("5. View campaigns")
        print("6. Export messages")
        print("7. Settings and configuration")
        print("8. Exit")
        print()
    
    def get_user_input(self, prompt: str, default: str = None) -> str:
        """Get input from user with optional default."""
        if default:
            prompt = f"{prompt} [{default}]: "
        else:
            prompt = f"{prompt}: "
        
        user_input = input(prompt).strip()
        return user_input if user_input else default
    
    def generate_message(self):
        """Generate personalized outreach message."""
        self.print_header("Generate Personalized Outreach Message")
        
        # Get candidate info
        candidate_name = self.get_user_input("Candidate name")
        candidate_role = self.get_user_input("Candidate's current role")
        candidate_company = self.get_user_input("Candidate's current company")
        candidate_skills = self.get_user_input("Key skills")
        
        if not candidate_name:
            print("❌ Candidate name required")
            return
        
        # Get position info
        position_title = self.get_user_input("Position we're offering")
        position_team = self.get_user_input("Team (optional)", "our team")
        
        # Get tone preference
        print("\nTone preference:")
        print("1. Professional & Formal")
        print("2. Friendly & Casual")
        print("3. Enthusiastic & Energetic")
        print("4. Straightforward & Direct")
        tone_choice = input("Select tone (1-4): ").strip()
        
        tone_map = {
            '1': 'professional',
            '2': 'friendly',
            '3': 'enthusiastic',
            '4': 'direct'
        }
        tone = tone_map.get(tone_choice, 'professional')
        
        print("\n🤖 Generating personalized message...\n")
        
        # Generate message (mock - full version uses Claude)
        message = self._generate_message_text(
            candidate_name,
            candidate_role,
            candidate_company,
            candidate_skills,
            position_title,
            position_team,
            tone
        )
        
        # Display message
        print("-" * 70)
        print("GENERATED MESSAGE:")
        print("-" * 70)
        print(message)
        print("-" * 70)
        
        # Save message
        self.last_message = {
            'candidate_name': candidate_name,
            'candidate_role': candidate_role,
            'candidate_company': candidate_company,
            'position_title': position_title,
            'tone': tone,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        self.messages.append(self.last_message)
        
        print("\n✅ Message generated successfully")
        
        # Ask if user wants to refine
        refine = input("\nRefine message? (y/n): ").strip().lower()
        if refine == 'y':
            print("\nWhat would you like to change?")
            change = input("  (e.g., 'make it shorter', 'add more enthusiasm'): ").strip()
            if change:
                print(f"🔄 Refining message based on: {change}")
                # In full implementation, would use Claude to refine
                print("✅ Message updated")
    
    def create_campaign(self):
        """Create an outreach campaign."""
        self.print_header("Create Outreach Campaign")
        
        campaign_name = self.get_user_input("Campaign name")
        position_title = self.get_user_input("Position title")
        target_audience = self.get_user_input("Target audience description")
        num_candidates = int(self.get_user_input("Number of candidates to reach out to", "5"))
        
        if not campaign_name or not position_title:
            print("❌ Campaign name and position required")
            return
        
        print(f"\n📧 Creating campaign '{campaign_name}'...\n")
        
        # Create sample outreach messages
        candidates = [
            {"name": f"Candidate {i+1}", "role": "ML Engineer", "company": f"Company {i+1}"}
            for i in range(min(num_candidates, 5))
        ]
        
        campaign = {
            'id': f"camp_{len(self.campaigns)+1}",
            'name': campaign_name,
            'position': position_title,
            'target_audience': target_audience,
            'candidates': candidates,
            'status': 'draft',
            'created': datetime.now().isoformat(),
            'messages_sent': 0
        }
        
        self.campaigns.append(campaign)
        
        print(f"Campaign Details:")
        print(f"  ID: {campaign['id']}")
        print(f"  Name: {campaign['name']}")
        print(f"  Position: {campaign['position']}")
        print(f"  Target Candidates: {len(candidates)}")
        print(f"  Status: {campaign['status']}")
        
        print(f"\n✅ Campaign created successfully")
        print("Next steps: Generate messages for each candidate")
    
    def view_templates(self):
        """Display message templates."""
        self.print_header("Message Templates")
        
        templates = {
            'technical_role': '''Hi [NAME],

I noticed your work in [SKILLS] and your impact at [COMPANY]. Your expertise aligns really well with what we're building on our [TEAM] team.

We're hiring for a [POSITION] role and I think you'd be a great fit. Would you be open to a quick conversation about the opportunity?

[CLOSING]''',
            'research_role': '''[NAME],

Your research in [SKILLS] caught my attention. We're solving similar problems at [COMPANY], and I'd love to discuss how your background could translate to our [POSITION] role.

Open to a chat?

[CLOSING]''',
            'executive': '''[NAME],

Leading a [POSITION] role in AI/ML space. Your track record at [COMPANY] suggests we have similar vision about [SKILLS].

Interested in exploring together?

[CLOSING]'''
        }
        
        print("Available Templates:\n")
        for i, (name, template) in enumerate(templates.items(), 1):
            print(f"{i}. {name.replace('_', ' ').title()}")
            print(f"   {template[:60]}...\n")
        
        print("Note: In full implementation, select a template and customize with Claude")
    
    def view_last_message(self):
        """Display last generated message."""
        self.print_header("Last Message")
        
        if not self.last_message:
            print("❌ No messages generated yet")
            return
        
        msg = self.last_message
        print(f"Candidate: {msg['candidate_name']} ({msg['candidate_role']}) @ {msg['candidate_company']}")
        print(f"Position: {msg['position_title']}")
        print(f"Tone: {msg['tone']}")
        print(f"Generated: {msg['timestamp']}\n")
        print("Message:")
        print("-" * 70)
        print(msg['message'])
        print("-" * 70)
    
    def view_campaigns(self):
        """Display all campaigns."""
        self.print_header("Outreach Campaigns")
        
        if not self.campaigns:
            print("❌ No campaigns created yet")
            return
        
        for i, camp in enumerate(self.campaigns, 1):
            print(f"{i}. {camp['name']}")
            print(f"   Position: {camp['position']}")
            print(f"   Candidates: {len(camp['candidates'])}")
            print(f"   Status: {camp['status']}")
            print(f"   Sent: {camp['messages_sent']}")
            print()
    
    def export_messages(self):
        """Export messages to file."""
        self.print_header("Export Messages")
        
        if not self.messages:
            print("❌ No messages to export")
            return
        
        filename = self.get_user_input(
            "Filename",
            f"messages_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.messages, f, indent=2)
            print(f"✅ Exported {len(self.messages)} messages to {filename}")
        except Exception as e:
            print(f"❌ Export failed: {e}")
    
    def show_settings(self):
        """Show configuration."""
        self.print_header("Settings")
        
        print("Outreach Agent Configuration:")
        print(f"  Config File: config.yaml")
        print(f"  Claude Model: claude-sonnet-4-5")
        print(f"  Temperature: 0.7 (creative)")
        print(f"  Messages Generated: {len(self.messages)}")
        print(f"  Campaigns Created: {len(self.campaigns)}")
    
    def _generate_message_text(
        self,
        candidate_name: str,
        candidate_role: str,
        candidate_company: str,
        candidate_skills: str,
        position_title: str,
        position_team: str,
        tone: str
    ) -> str:
        """Generate personalized message text."""
        
        tone_starters = {
            'professional': f"Hi {candidate_name},\n\nI came across your profile",
            'friendly': f"Hey {candidate_name}!\n\nYour work recently caught my eye",
            'enthusiastic': f"Hi {candidate_name}!\n\nI'm really impressed by your background",
            'direct': f"{candidate_name},\n\nWant to chat about an exciting opportunity?"
        }
        
        tone_closings = {
            'professional': "Looking forward to hearing from you.",
            'friendly': "Would love to chat if you're interested!",
            'enthusiastic': "This could be a great next chapter for you!",
            'direct': "Let me know your thoughts."
        }
        
        starter = tone_starters.get(tone, tone_starters['professional'])
        closing = tone_closings.get(tone, tone_closings['professional'])
        
        message = f"""{starter}

I noticed your expertise in {candidate_skills} from your time at {candidate_company}. 
Your approach to {candidate_skills} aligns really well with what we're building on {position_team}.

We're actively hiring for a {position_title} role, and I think you'd be a fantastic fit. 
The role involves [cutting-edge work in your domain], which seems like it matches your interests perfectly.

Would you be open to a 20-minute call to explore this opportunity?

{closing}

Best,
[Your Name]
Tesla Recruiting
"""
        return message
    
    def run(self):
        """Main CLI loop."""
        print("\n🚀 AI Talent Outreach Agent - Interactive CLI")
        
        while True:
            self.print_menu()
            choice = input("Select option (1-8): ").strip()
            
            if choice == "1":
                self.generate_message()
            elif choice == "2":
                self.create_campaign()
            elif choice == "3":
                self.view_templates()
            elif choice == "4":
                self.view_last_message()
            elif choice == "5":
                self.view_campaigns()
            elif choice == "6":
                self.export_messages()
            elif choice == "7":
                self.show_settings()
            elif choice == "8":
                print("\n👋 Goodbye!\n")
                break
            else:
                print("❌ Invalid option. Please try again.")


def main():
    """Entry point."""
    cli = OutreachCLI()
    cli.run()


if __name__ == "__main__":
    main()
