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

## Usage

### Generate a Single Outreach Message
```bash
outreach-agent --candidate candidate.json --job job_requirements.json
```

### Generate Batch Messages
```bash
outreach-agent --candidate candidates.json --job job_requirements.json --batch --output messages.json
```

## Configuration

See `config.yaml` for message generation parameters and tone settings.

## Data Format

### Candidate Profile (JSON)
```json
{
  "id": "cand_001",
  "name": "Dr. Jane Smith",
  "current_role": "ML Research Scientist",
  "skills": ["Python", "PyTorch", "Computer Vision"],
  "publications": ["Vision Transformers", "Object Detection Survey"],
  "research_interests": ["Generative Models", "Multimodal Learning"],
  "location": "San Francisco, CA"
}
```

### Job Requirements (JSON)
```json
{
  "id": "job_001",
  "title": "AI Engineer, Computer Vision",
  "team": "Autopilot Vision",
  "domain": "Computer Vision",
  "key_projects": ["World Models", "Video Understanding"],
  "compensation": "$176k - $420k"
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