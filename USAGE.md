# Running AI Talent Outreach Agent: User Guides

Guide for using the interactive CLI and web dashboard to generate and manage personalized recruiting messages.

## ⚡ Quick Start

### Prerequisites
```bash
pip install flask python-dotenv
```

### Starting the Interfaces

**CLI (Terminal):**
```bash
python interactive_cli.py
```

**Web Dashboard (Browser):**
```bash
python app.py
# Open: http://localhost:5002
```

---

## 🎯 Interactive CLI Usage

Generate personalized recruiting messages from your terminal.

### Starting
```bash
python interactive_cli.py
```

### Main Menu Options

**Option 1: Generate Personalized Message**
- Enter candidate details (name, current role, company, skills)
- Specify position you're hiring for
- Choose message tone (professional, friendly, enthusiastic, direct)
- See AI-generated message
- Option to refine the message

**Option 2: Create Outreach Campaign**
- Name your campaign
- Specify target position
- Define target audience
- Select number of candidates
- Generate campaign in draft mode

**Option 3: View Message Templates**
- See available message templates
- Technical role template
- Research role template
- Executive template
- Use as starting points for custom messages

**Option 4: View Last Message**
- Display the most recent generated message
- Review tone, candidate, and position
- Quick reference

**Option 5: View Campaigns**
- List all created campaigns
- See status of each campaign
- Check number of candidates
- View messages sent count

**Option 6: Export Messages**
- Save all generated messages to JSON file
- Timestamped filename
- Share with team

**Option 7: Settings**
- View current configuration
- Check Claude model settings
- See message count and campaign count

**Option 8: Exit**

### Example: Generate Single Message

```bash
$ python interactive_cli.py

Select option: 1

Candidate name: Jane Smith
Candidate's current role: Senior ML Engineer
Candidate's current company: Google Brain
Key skills: Transformers, Research

Position we're offering: Senior AI Research Scientist
Team (optional): AI Research

Tone preference:
1. Professional & Formal
2. Friendly & Casual
3. Enthusiastic & Energetic
4. Straightforward & Direct

Select tone (1-4): 3

🤖 Generating personalized message...

----------------------------------------------------------------------
GENERATED MESSAGE:
----------------------------------------------------------------------
Hi Jane!

I'm really impressed by your background in Transformers from your research at Google Brain.
Your approach aligns really well with what we're building on our AI Research team.

We're actively hiring for a Senior AI Research Scientist role, which seems like it matches 
your interests perfectly.

Would you be open to a 20-minute call to explore this opportunity?

Looking forward to hearing from you!

Best,
[Your Name]
Tesla Recruiting
----------------------------------------------------------------------

✅ Message generated successfully

Refine message? (y/n): n
```

### Example: Create Campaign

```bash
$ python interactive_cli.py

Select option: 2

Campaign name: Q1 2024 AI Researchers
Position title: Senior AI Research Scientist
Target audience description: ML researchers with published papers, 5+ years experience
Number of candidates to reach out to: 3

📧 Creating campaign 'Q1 2024 AI Researchers'...

Campaign Details:
  ID: camp_1
  Name: Q1 2024 AI Researchers
  Position: Senior AI Research Scientist
  Target Candidates: 3
  Status: draft

✅ Campaign created successfully
Next steps: Generate messages for each candidate
```

---

## 🌐 Web Dashboard Usage

Browser-based interface for generating messages and managing campaigns.

### Starting
```bash
python app.py
# Then open: http://localhost:5002
```

### Features

**Tab 1: ✍️ Generate Message**
- Two-column form (left: candidate, right: position)
- Tone selector with 4 options
- Real-time preview
- Copy button for quick clipboard copy
- Export button for JSON download
- Word count displayed

**Tab 2: 📢 Create Campaign**
- Campaign name and position
- Target audience description
- Dynamic candidate list
- Add as many candidates as needed
- Generate all messages at once
- Export entire campaign

**Tab 3: ❓ Help**
- Usage instructions
- Message tone explanations
- Tips and best practices

### Example: Web Dashboard Workflow

**1. Open Dashboard**
```
http://localhost:5002
```

**2. Click "✍️ Generate Message" Tab (already selected)**
- Fill left side: Candidate details
- Fill right side: Position details
- Choose tone (default: Professional)
- Click "Generate Message"

**3. See Generated Message**
- Preview in large text box
- Word count shown
- Professional tone selected
- Options to copy or export

**4. Try Different Tone**
- Click another tone (e.g., Friendly)
- Message regenerates with same content but different style
- Compare tones

**5. Create Campaign**
- Switch to "📢 Create Campaign" tab
- Enter campaign name
- Specify position
- Add multiple candidates with "+ Add Candidate"
- Click "Create Campaign"
- See all messages generated
- Export entire campaign

---

## 📧 Message Tone Explanations

### 💼 Professional
**Use when:** Traditional recruiting, formal relationships, senior-level candidates
```
Hi Jane,

I came across your profile and noticed your expertise in transformers 
from your work at Google Brain...
```

### 😊 Friendly
**Use when:** Casual culture, junior candidates, warm relationship building
```
Hey Jane!

Your work recently caught my eye - I especially loved your approach to 
transformers research...
```

### 🚀 Enthusiastic
**Use when:** Startup culture, energy-focused candidates, exciting projects
```
Hi Jane!

I'm really impressed by your background in transformers. Your approach 
aligns perfectly with what we're building...
```

### 📍 Direct
**Use when:** Time-sensitive, experienced professionals, straightforward approach
```
Jane,

Want to chat about an exciting AI Research opportunity? Your background 
in transformers is exactly what we need...
```

---

## 💾 Exporting Messages

### CLI Export
```
Select option: 6
Filename: q1_research_outreach.json
✅ Exported 5 messages to q1_research_outreach.json
```

### Web Export
- Individual message: Click "📥 Export" on result
- Campaign: Click "📥 Export Campaign" on results
- Browser downloads JSON file

### JSON Format (Single Message)
```json
{
  "candidate_name": "Jane Smith",
  "position_title": "Senior AI Research Scientist",
  "tone": "enthusiastic",
  "message": "Hi Jane!...",
  "word_count": 120,
  "timestamp": "2024-03-07T19:30:00"
}
```

### JSON Format (Campaign)
```json
{
  "id": "camp_1",
  "name": "Q1 2024 AI Researchers",
  "position": "Senior AI Research Scientist",
  "candidates_count": 3,
  "messages": [
    {
      "candidate": {"name": "Jane Smith", "company": "Google"},
      "message": "...",
      "status": "draft"
    },
    ...
  ]
}
```

---

## 🎨 Usage Scenarios

### Scenario 1: Quick Single Message
```bash
python interactive_cli.py
# Option 1: Generate
# Enter candidate and position
# See message instantly
# Copy and paste into email
```

### Scenario 2: Batch Outreach Campaign
```bash
python app.py
# Open browser at localhost:5002
# Go to "Create Campaign" tab
# Add 5-10 candidates
# Generate all messages
# Export JSON with all messages
# Paste into your recruiting tool
```

### Scenario 3: Test Different Tones
```bash
python app.py
# Go to "Generate Message" tab
# Fill in candidate and position
# Generate with "Professional" tone
# See message
# Click "Friendly" tone
# See same message, different style
# Choose best fit
```

### Scenario 4: Share with Recruiting Team
```bash
python app.py
# Generate or create campaign
# Click "Export"
# Share JSON file with team
# All messages in one file
# Ready for distribution
```

---

## ⚙️ Configuration

### Environment Variables (.env)
```
ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-5
ANTHROPIC_VERTEX_BASE_URL=...
ANTHROPIC_AUTH_TOKEN=...
```

### Config File (config.yaml)
```yaml
outreach:
  model: claude-sonnet-4-5
  temperature: 0.7
  tone_options:
    - professional
    - friendly
    - enthusiastic
    - direct
```

---

## 🔧 Troubleshooting

**Port 5002 already in use?**
```bash
# Edit app.py, change port=5002 to port=5003
python app.py
```

**Can't generate message?**
- Make sure candidate name is filled
- Make sure position title is filled
- Try simpler names first

**Export not working?**
- Check download folder
- Try different filename
- Ensure write permissions

---

## 💡 Best Practices

1. **Match Tone to Culture**
   - Startup/young company → Friendly/Enthusiastic
   - Enterprise/traditional → Professional
   - Team-focused → Friendly
   - Executive → Professional/Direct

2. **Be Specific About Skills**
   - Use actual skill names vs. general categories
   - Mention specific achievements if known
   - Reference actual projects or research

3. **Keep Messages Concise**
   - Target 100-150 words
   - 2-3 short paragraphs
   - Clear call to action

4. **Personalize Every Message**
   - Don't send batch messages as-is
   - Add candidate-specific details
   - Reference their company/work when possible

5. **Use Campaigns for Efficiency**
   - Generate all messages at once
   - Batch export for distribution
   - Track which candidates were outreached

---

## 📱 Both Interfaces

|  | CLI | Web |
|---|-----|-----|
| Speed | ⚡ Fast | 📱 Visual |
| Single message | ✅ Yes | ✅ Yes |
| Campaign | ✅ Yes | ✅ Yes |
| Tone selection | ✅ Menu | ✅ Buttons |
| Message refine | ✅ Yes | ❌ Manual |
| Export | ✅ JSON | ✅ JSON |
| Sharing | 📄 File | 🌐 Browser |

---

## 🚀 Next Steps

1. Try CLI: `python interactive_cli.py`
2. Try web: `python app.py` → http://localhost:5002
3. Generate your first message
4. Try different tones
5. Create a campaign for your open roles
6. Export and share with recruiting team

Happy recruiting! 📧
