# AI Talent Outreach Agent

An agentic AI-powered tool for generating personalized recruiting messages. This agent crafts authentic, compelling outreach emails tailored to individual candidates and opportunities.

## Features

- **AI-Generated Messages**: Uses Claude to create personalized recruiting emails
- **Candidate-Centric**: References candidate's specific work, publications, and achievements
- **Authentic Tone**: Generates genuine, researcher-friendly outreach (no generic templates)
- **Batch Processing**: Generate emails for multiple candidates efficiently
- **Customizable Templates**: Configure message tone, length, and focus areas
- **Export Ready**: Output messages in multiple formats for distribution

## Installation

1. Clone the repository:
```bash
git clone https://github.com/shashanksangar/ai-talent-outreach-agent.git
cd ai-talent-outreach-agent
```

2. Install dependencies:
```bash
pip install -e .
```

3. Configure environment:
```bash
cp .env.example .env
# Add your API keys and configurations
```

## Quick Start

### Interactive CLI
```bash
python interactive_cli.py
```
Menu-driven terminal interface to generate messages and manage campaigns.

### Web Dashboard
```bash
python app.py
# Open: http://localhost:5002
```
Browser-based interface for visual message generation and campaign management.

## Usage

### CLI: Generate Single Message
```bash
python interactive_cli.py
# Select option 1: Generate Personalized Message
# Enter candidate details
# Enter position details
# Choose tone (professional/friendly/enthusiastic/direct)
# View AI-generated message
```

### CLI: Create Outreach Campaign
```bash
python interactive_cli.py
# Select option 2: Create Outreach Campaign
# Name your campaign
# Specify position and target audience
# Generate messages for multiple candidates at once
```

### Web: Generate Messages
1. Start server: `python app.py`
2. Open: http://localhost:5002
3. Use "Generate Message" tab for single messages
4. Use "Create Campaign" tab for batch generation
5. Export to JSON for sharing

## Configuration

Edit `config.yaml` to customize:
- AI model selection (default: claude-sonnet-4-5)
- Message temperature/creativity level
- Tone options
- Export format preferences

Required environment variables in `.env`:
```
ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-5
ANTHROPIC_VERTEX_BASE_URL=your_vertex_ai_base_url
ANTHROPIC_AUTH_TOKEN=your_auth_token
```

## Features

- **🎯 Multiple Tone Options**: Professional, Friendly, Enthusiastic, Direct
- **👤 Candidate-Focused**: Personalized messages based on background and skills
- **📢 Batch Processing**: Generate campaigns for multiple candidates efficiently
- **💾 Easy Export**: Save messages as JSON for distribution
- **🖥️ Dual Interface**: CLI for terminal users, web dashboard for visual workflow
- **⚡ AI-Powered**: Uses Claude for authentic, compelling copy

## Message Tones Explained

| Tone | Best For | Example Use |
|------|----------|-------------|
| **Professional** | Enterprise, senior roles | Formal recruiting outreach |
| **Friendly** | Startup culture, junior candidates | Warm, collaborative approach |
| **Enthusiastic** | Energy-focused roles, growth teams | Exciting opportunity emphasis |
| **Direct** | Time-sensitive, experienced professionals | Straightforward proposition |

## Data Formats

### Input: Candidate Details (Interactive Forms)
When using the interface, provide:
- Candidate name
- Current role/title
- Current company
- Key skills (comma-separated)
- Optional: publications, achievements

### Input: Job Requirements
- Position title
- Team name (optional)
- Key responsibilities
- Required skills

### Output: Exported Messages (JSON)
```json
{
  "candidate_name": "Jane Smith",
  "position_title": "Senior AI Research Scientist",
  "tone": "friendly",
  "message": "Hi Jane!\n\nI'm really impressed by your background...",
  "word_count": 145,
  "timestamp": "2024-03-07T19:30:00",
  "status": "draft"
}
```

### Output: Campaign Export (JSON)
```json
{
  "id": "camp_1",
  "name": "Q1 2024 AI Researchers",
  "position": "Senior AI Research Scientist",
  "created_at": "2024-03-07T19:30:00",
  "candidate_count": 3,
  "messages": [
    {
      "candidate_name": "Jane Smith",
      "tone": "friendly",
      "message": "..."
    }
  ]
}
```

## Message Generation Features

- **Research-Aware**: References candidate's specific publications and work
- **Value-Focused**: Highlights alignment with Tesla's AI challenges
- **Tone-Adaptive**: Adjusts formality based on candidate background
- **Authentic**: Avoids generic language, emphasizes genuine interest
- **Call-to-Action**: Includes clear next steps for candidate response

## Contributing

Part of the AI Talent Copilot ecosystem. See main project for guidelines.