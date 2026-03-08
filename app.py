#!/usr/bin/env python3
"""
Web Interface for AI Talent Outreach Agent

Flask-based application for generating and managing personalized recruiting messages.
"""

from flask import Flask, render_template, request, jsonify, send_file
import json
import logging
from datetime import datetime
import io

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Store data in session
message_cache = {}
campaigns_cache = {}


@app.route('/')
def index():
    """Home page."""
    return render_template('index.html')


@app.route('/api/generate-message', methods=['POST'])
def api_generate_message():
    """Generate a personalized outreach message."""
    try:
        data = request.json
        
        candidate_name = data.get('candidate_name', '').strip()
        candidate_role = data.get('candidate_role', '').strip()
        candidate_company = data.get('candidate_company', '').strip()
        candidate_skills = data.get('candidate_skills', '').strip()
        position_title = data.get('position_title', '').strip()
        tone = data.get('tone', 'professional')
        
        if not all([candidate_name, position_title]):
            return jsonify({'error': 'Candidate name and position required'}), 400
        
        logger.info(f"Generating message for {candidate_name} - {position_title}")
        
        # Generate message (mock - full uses Claude)
        message = _generate_message(
            candidate_name,
            candidate_role,
            candidate_company,
            candidate_skills,
            position_title,
            tone
        )
        
        result = {
            'candidate_name': candidate_name,
            'position_title': position_title,
            'tone': tone,
            'message': message,
            'word_count': len(message.split()),
            'timestamp': datetime.now().isoformat()
        }
        
        session_id = f"msg_{datetime.now().timestamp()}"
        message_cache[session_id] = result
        
        return jsonify({'success': True, 'session_id': session_id, 'result': result})
    
    except Exception as e:
        logger.exception("Message generation error")
        return jsonify({'error': str(e)}), 500


@app.route('/api/create-campaign', methods=['POST'])
def api_create_campaign():
    """Create an outreach campaign."""
    try:
        data = request.json
        
        campaign_name = data.get('campaign_name', '').strip()
        position_title = data.get('position_title', '').strip()
        target_audience = data.get('target_audience', '').strip()
        candidates = data.get('candidates', [])
        
        if not all([campaign_name, position_title, candidates]):
            return jsonify({'error': 'Campaign name, position, and candidates required'}), 400
        
        # Generate messages for all candidates
        messages = []
        for cand in candidates:
            msg = _generate_message(
                cand.get('name', 'Candidate'),
                cand.get('role', ''),
                cand.get('company', ''),
                cand.get('skills', ''),
                position_title,
                'professional'
            )
            messages.append({
                'candidate': cand,
                'message': msg,
                'status': 'draft'
            })
        
        campaign = {
            'id': f"camp_{len(campaigns_cache)+1}",
            'name': campaign_name,
            'position': position_title,
            'target_audience': target_audience,
            'candidates_count': len(candidates),
            'messages': messages,
            'created': datetime.now().isoformat(),
            'status': 'draft'
        }
        
        session_id = f"camp_{datetime.now().timestamp()}"
        campaigns_cache[session_id] = campaign
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'campaign': campaign,
            'messages_count': len(messages)
        })
    
    except Exception as e:
        logger.exception("Campaign creation error")
        return jsonify({'error': str(e)}), 500


@app.route('/api/export/<session_id>', methods=['GET'])
def api_export(session_id):
    """Export message or campaign as JSON."""
    try:
        data = message_cache.get(session_id) or campaigns_cache.get(session_id)
        
        if not data:
            return jsonify({'error': 'Session not found'}), 404
        
        json_data = json.dumps(data, indent=2)
        
        filename = f"outreach_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        return send_file(
            io.BytesIO(json_data.encode()),
            mimetype='application/json',
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        logger.exception("Export error")
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check."""
    return jsonify({'status': 'ok', 'service': 'AI Talent Outreach Agent'})


def _generate_message(
    candidate_name: str,
    candidate_role: str,
    candidate_company: str,
    candidate_skills: str,
    position_title: str,
    tone: str
) -> str:
    """Generate personalized message."""
    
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
    
    skills_text = f" in {candidate_skills}" if candidate_skills else ""
    company_text = f" at {candidate_company}" if candidate_company else ""
    role_text = f" as a {candidate_role}" if candidate_role else ""
    
    message = f"""{starter}

I noticed your expertise{skills_text} from your experience{role_text}{company_text}. Your approach aligns really well with what we're building.

We're hiring for a {position_title} role, and I think you'd be a fantastic fit. The role involves cutting-edge work in your domain, which seems like it matches your interests perfectly.

Would you be open to a quick 20-minute call to explore this opportunity?

{closing}

Best,
[Your Name]
Tesla Recruiting"""
    
    return message


if __name__ == '__main__':
    print("\n🚀 Starting AI Talent Outreach Agent Web Interface")
    print("📍 Access at: http://localhost:5002")
    print("   API Docs: http://localhost:5002/api/health\n")
    
    app.run(debug=True, host='0.0.0.0', port=5002)
