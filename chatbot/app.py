from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import random
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

class WiCySChatbot:
    def __init__(self):
        self.initialize_knowledge_base()
        self.user_context = {
            'questions_asked': []
        }
        
    def initialize_knowledge_base(self):
        """Initialize WiCyS India knowledge base"""
        self.knowledge = {
            'wicys_india': {
                'leadership': [
                    'Lekshmi Nair – President',
                    'Sarita Padmini – Vice President', 
                    'Janhavi Vij – Treasurer',
                    'Abhilasha Vyas – Secretary',
                    'Arathy Nair – Outreach Coordinator',
                    'Nishtha Kamra – Membership Chair'
                ],
                'contact': {
                    'email': 'WiCySIndia@wicys.org',
                    'website': 'WiCyS India'
                },
                'description': 'WiCyS India is the Indian affiliate of Women in Cybersecurity (WiCyS), a global nonprofit dedicated to recruiting, retaining and advancing women in cybersecurity through mentorship, training, networking and career opportunities.'
            },
            
            'global_wicys': {
                'founded': '2013 by Dr. Ambareen Siraj through a National Science Foundation grant',
                'mission': 'Recruiting, retaining and advancing women in cybersecurity',
                'tagline': '"We sisters" - a sisterhood for women in cybersecurity'
            },
            
            'membership': {
                'types': [
                    'Student Membership (Free with .edu email)',
                    'Professional Membership',
                    'Corporate Membership'
                ],
                'benefits': [
                    'Technical training and professional development',
                    'Mentorship programs',
                    'Networking opportunities',
                    'Career resources and job board',
                    'Conference access and discounts',
                    'Leadership development'
                ],
                'how_to_join': 'Visit wicys.org, click "Become a Member", select type, choose India as affiliate'
            },
            
            'affiliates': {
                'india_quote': '"We are more powerful when we empower each other" - Sabna Sainudeen, President WiCyS India Affiliate',
                'types': [
                    'Regional Affiliates (state-based)',
                    'Corporate Affiliates (company-based)',
                    'Specialty Affiliates (sector-based)'
                ]
            },
            
            'student_chapters': {
                'indian_universities': [
                    'Amrita School of Engineering – Amrita Vishwa Vidyapeetham',
                    'Atmiya University',
                    'Cochin University of Science and Technology',
                    'PSNA College Of Engineering And Technology',
                    'Rashtriya Raksha University, Lavad',
                    'Sathyabama Institute of Science and Technology',
                    'Sri Eshwar College of Engineering',
                    'SRM Institute of Science and Technology',
                    'St.Joseph\'s Group Of Institutions',
                    'Velagapudi Ramakrishna Siddhartha Engineering College',
                    'VIT Bhopal University – Madhya Pradesh'
                ],
                'how_to_start': 'Need 5+ students and a faculty advisor. Contact studentchapters@wicys.org',
                'benefits': 'Workshops, CTFs, networking, career guidance, conference opportunities'
            },
            
            'programs': {
                'list': [
                    'Security Training Scholarship',
                    'Mentorship Program',
                    'Vulnerability Disclosure Program (VDP)',
                    'Career development webinars',
                    'Capture the Flag (CTF) challenges',
                    'Conference participation'
                ],
                'scholarship': 'WiCyS Security Training Scholarship - multi-staged opportunity to launch/advance cybersecurity careers',
                'mentorship': 'Structured 6-month mentor-mentee matching program'
            },
            
            'events': {
                'upcoming': [
                    'WiCyS VDP | Applications Open (May 2025 - April 2026)',
                    'WiCyS Security Training Scholarship (Sep 2025 - July 2026)',
                    'Webinar: Rethinking GRC (Jan 20, 2026)',
                    'Webinar: Securing the AI Agent (Jan 21, 2026)',
                    'WiCyS 2026 Conference - Annual flagship event'
                ],
                'webinars': 'Regular global webinars on cybersecurity topics'
            },
            
            'faq': {
                'what_is_wicys': 'Women in Cybersecurity (WiCyS) is a global community (2013) dedicated to recruiting, retaining and advancing women in cybersecurity careers.',
                'who_can_join': 'Anyone supporting women in cybersecurity - students, professionals, academics, researchers, and allies of all genders.',
                'cost': 'Student membership is FREE with .edu email. Professional membership has annual fees.',
                'benefits': 'Networking, mentorship, training, career opportunities, conference access, community support.',
                'how_start_chapter': 'Need 5+ members + faculty advisor. Contact studentchapters@wicys.org or info@wicys.org'
            }
        }
        
    def find_best_answer(self, question):
        """Find the best answer for user's question - optimized for speed"""
        question_lower = question.lower().strip()
        
        # Fast path: Check exact greetings first (with word boundary check)
        greetings = ['hello', 'hi', 'hey', 'greetings']
        is_greeting = any(word == question_lower or question_lower.startswith(word + ' ') for word in greetings)
        if is_greeting:
            return self.get_greeting()
        
        # Help request
        if 'help' in question_lower or 'what can you do' in question_lower:
            return self.get_help_response()
        
        # Student chapter queries (check BEFORE greeting keywords)
        if any(w in question_lower for w in ['student chapter', 'student chapters', 'chapter', 'university', 'college', 'chapters']):
            return self.get_student_chapter_response()
        
        # Leadership queries
        if any(w in question_lower for w in ['leader', 'president', 'team', 'who leads', 'who is', 'meet the']):
            return self.get_leadership_response()
        
        # Contact queries
        if any(w in question_lower for w in ['contact', 'email', 'reach', 'get in touch', 'mail']):
            return self.get_contact_response()
        
        # Membership queries
        if any(w in question_lower for w in ['join', 'member', 'sign up', 'become member', 'membership', 'cost', 'free']):
            return self.get_membership_response()
        
        # Event queries
        if any(w in question_lower for w in ['event', 'conference', 'webinar', 'meetup', 'upcoming', 'schedule']):
            return self.get_events_response()
        
        # Program queries
        if any(w in question_lower for w in ['program', 'scholarship', 'mentorship', 'training', 'vdp']):
            return self.get_programs_response()
        
        # Affiliate queries
        if 'affiliate' in question_lower:
            return self.get_affiliate_response()
        
        # General WiCyS questions
        if any(w in question_lower for w in ['what is wicys', 'what is women', 'about wicys']):
            return self.get_general_wicys_response()
        
        # Fallback search
        return self.search_knowledge(question_lower)
    
    def get_greeting(self):
        """Friendly greeting response"""
        greetings = [
            "Hello! 👋 I'm your WiCyS Companion! How can I help you discover WiCyS India today?",
            "Hi there! 🌟 Welcome! I'm here to guide you through everything WiCyS India has to offer.",
            "Greetings! 😊 I'm your WiCyS India companion. What would you like to explore?"
        ]
        return random.choice(greetings)
    
    def get_help_response(self):
        """Help response with friendly touch"""
        return """I can help you with:

🏛️ <strong>Leadership & Contact</strong> - Meet the WiCyS India team
🤝 <strong>Membership</strong> - Join as student or professional  
🎓 <strong>Student Chapters</strong> - Universities in India
📅 <strong>Events & Programs</strong> - Upcoming opportunities
🌐 <strong>Affiliates</strong> - Professional networks
💼 <strong>Career Support</strong> - Mentorship & scholarships

What would you like to explore? I'm here to help! 🌟"""
    
    def get_leadership_response(self):
        """Leadership response"""
        leaders = self.knowledge['wicys_india']['leadership']
        response = "🏛️ <strong>Meet the WiCyS India Leadership Team:</strong>\n\n"
        for leader in leaders:
            response += f"• {leader}\n"
        response += f"\n📧 <strong>Contact:</strong> {self.knowledge['wicys_india']['contact']['email']}\n"
        response += "They're always happy to connect with new members! 🌟"
        return response
    
    def get_contact_response(self):
        """Contact response with friendly touch"""
        return f"""📧 <strong>Here's how to reach WiCyS India:</strong>

<strong>Primary Contact:</strong>
• Email: {self.knowledge['wicys_india']['contact']['email']}
• Website: {self.knowledge['wicys_india']['contact']['website']}

<strong>Global WiCyS Contacts:</strong>
• General: info@wicys.org
• Student Chapters: studentchapters@wicys.org

<strong>Social Media:</strong>
Follow @WiCyS_India for updates

Feel free to reach out — they're always happy to hear from you! 💜"""
    
    def get_membership_response(self):
        """Membership response with friendly touch"""
        return f"""🎫 <strong>Welcome to WiCyS Membership!</strong>

<strong>Membership Types:</strong>
{chr(10).join(['• ' + mtype for mtype in self.knowledge['membership']['types']])}

<strong>Key Benefits:</strong>
{chr(10).join(['• ' + benefit for benefit in self.knowledge['membership']['benefits']])}

<strong>How to Join:</strong>
1. {self.knowledge['membership']['how_to_join']}
2. Student membership is FREE with .edu email
3. Select "India" as your affiliate region

<strong>Students:</strong> Your .edu email gets you FREE membership — join our amazing community today! 🎉"""
    
    def get_student_chapter_response(self):
        """Student chapter response with friendly touch"""
        indian_unis = self.knowledge['student_chapters']['indian_universities']
        response = f"""🎓 <strong>WiCyS Student Chapters in India:</strong>

<strong>Indian Universities ({len(indian_unis)} total):</strong>
{chr(10).join(['• ' + uni for uni in indian_unis])}

<strong>How to Start a Chapter:</strong>
• {self.knowledge['student_chapters']['how_to_start']}
• Contact: studentchapters@wicys.org

<strong>Chapter Benefits:</strong>
• {self.knowledge['student_chapters']['benefits']}
• Priority for scholarships
• Networking with professionals

Ready to bring WiCyS to your campus? Let's do this! 🚀"""
        return response
    
    def get_events_response(self):
        """Events response with friendly touch"""
        events = self.knowledge['events']['upcoming'][:5]
        return f"""📅 <strong>Upcoming WiCyS Events:</strong>

{chr(10).join(['• ' + event for event in events])}

<strong>Regular Activities:</strong>
• Monthly global webinars
• Affiliate meetups across India
• Student chapter events
• Virtual workshops and training

<strong>Stay Updated:</strong>
1. Subscribe to WiCyS India newsletter
2. Follow @WiCyS_India on social media
3. Check wicys.org/events

Most webinars are free and open to all — join us! 🎯"""
    
    def get_programs_response(self):
        """Programs response with friendly touch"""
        programs = self.knowledge['programs']['list']
        return f"""💼 <strong>WiCyS Programs & Initiatives:</strong>

<strong>Available Programs:</strong>
{chr(10).join(['• ' + program for program in programs])}

<strong>🎓 Security Training Scholarship:</strong>
{self.knowledge['programs']['scholarship']}

<strong>👥 Mentorship Program:</strong>
{self.knowledge['programs']['mentorship']}

<strong>🔒 Vulnerability Disclosure Program:</strong>
Hands-on training in identifying/reporting vulnerabilities. Applications open May 2025 - April 2026.

<strong>Eligibility:</strong> Most programs require WiCyS membership. Student programs have additional opportunities!

These programs can really boost your career — check them out! 💪"""
    
    def get_affiliate_response(self):
        """Affiliate response with friendly touch"""
        return f"""🌐 <strong>WiCyS Professional Affiliates:</strong>

{self.knowledge['affiliates']['india_quote']}

<strong>Affiliate Types:</strong>
{chr(10).join(['• ' + atype for atype in self.knowledge['affiliates']['types']])}

<strong>Benefits:</strong>
• Local networking and community
• Mentorship opportunities
• Regional events and workshops
• Leadership development

<strong>How to Join WiCyS India Affiliate:</strong>
1. Become a WiCyS member
2. Select "India" as affiliate region
3. Contact {self.knowledge['wicys_india']['contact']['email']}

<strong>Starting an Affiliate:</strong> Need 5+ WiCyS members. Contact info@wicys.org

Grow together with your local community! 🤝"""
    
    def get_general_wicys_response(self):
        """General WiCyS response with friendly touch"""
        return f"""🛡️ <strong>Women in Cybersecurity (WiCyS)</strong>

<strong>Founded:</strong> {self.knowledge['global_wicys']['founded']}

<strong>Mission:</strong> {self.knowledge['global_wicys']['mission']}

<strong>About:</strong> WiCyS is a global nonprofit community. We're called {self.knowledge['global_wicys']['tagline']} because we focus on community and empowerment.

<strong>Global Reach:</strong>
• 500+ volunteers worldwide
• 100+ student chapters globally
• 50+ professional affiliates
• Annual conference with thousands

<strong>Focus Areas:</strong>
1. <strong>Recruitment</strong> - Bringing more women into cybersecurity
2. <strong>Retention</strong> - Supporting women to grow in the field
3. <strong>Advancement</strong> - Helping women reach leadership positions

<strong>WiCyS India:</strong> The Indian affiliate connects local members to this global community.

Join us and be part of something amazing! 🌟"""
    
    def search_knowledge(self, question):
        """Fast fallback search"""
        keywords = {
            'free': 'Student membership is FREE with .edu email address. Join our wonderful community today! 🎉',
            'scholarship': self.knowledge['programs']['scholarship'] + ' — This could be your gateway to an amazing career!',
            'mentor': self.knowledge['programs']['mentorship'] + ' — Get matched with an experienced mentor!',
            'webinar': 'Regular global webinars at wicys.org/events — Learn from the best!',
            'conference': 'WiCyS 2026 Conference - Annual flagship event. Don\'t miss it! 🎪',
            'job': 'WiCyS offers job board, career fairs, and networking for members. Your next opportunity awaits! 💼',
            'career': 'Career development through mentorship, training, networking. Let\'s grow together! 🚀',
            'volunteer': 'WiCyS has 500+ volunteers. Make a difference! Contact info@wicys.org',
            'donate': 'Support WiCyS at wicys.org/donate — Every contribution matters! 💜'
        }
        
        for keyword, answer in keywords.items():
            if keyword in question:
                return answer
        
        return "I can help you with WiCyS India! Try asking about:\n• Membership & joining\n• Student chapters\n• Upcoming events\n• Contact info\n• Leadership team\n\nOr be more specific about what you're looking for! 😊"
    
    def process_message(self, message):
        """Process message with optimized speed"""
        self.user_context['questions_asked'].append(message)
        response = self.find_best_answer(message)
        suggestion = self.get_followup_suggestion(message.lower())
        
        return {
            'response': response,
            'suggestion': suggestion,
            'timestamp': datetime.now().isoformat()
        }
    
    def get_followup_suggestion(self, last_question):
        """Context-aware follow-up suggestions"""
        if 'member' in last_question or 'join' in last_question:
            return "What are the student chapter benefits?"
        elif 'student' in last_question or 'chapter' in last_question:
            return "How do I start a student chapter?"
        elif 'event' in last_question:
            return "Tell me about the Security Training Scholarship"
        elif 'contact' in last_question:
            return "Who are the WiCyS India leaders?"
        elif 'india' in last_question:
            return "What upcoming events are in India?"
        else:
            suggestions = [
                "Tell me about upcoming events",
                "How do I join WiCyS?",
                "Which Indian universities have chapters?",
                "What are the membership benefits?"
            ]
            return random.choice(suggestions)

# Initialize chatbot
chatbot = WiCySChatbot()

# Routes
@app.route('/')
def index():
    return render_template('chatbot.html')

@app.route('/widget')
def widget():
    return render_template('chatbot-widget.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '').strip()
    
    if not message:
        return jsonify({'error': 'No message provided'}), 400
    
    result = chatbot.process_message(message)
    return jsonify(result)

@app.route('/api/suggest', methods=['GET'])
def suggest():
    suggestions = [
        "Tell me about WiCyS India leadership",
        "How can I join WiCyS India?",
        "Which Indian universities have student chapters?",
        "What upcoming events does WiCyS have?",
        "How do I contact WiCyS India?",
        "What is the Security Training Scholarship?",
        "How to start a student chapter?",
        "What are the membership benefits?",
        "What is WiCyS and what does it do?"
    ]
    return jsonify({'suggestion': random.choice(suggestions)})

if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    
    print("=" * 50)
    print("🚀 WiCyS India Chatbot Starting...")
    print("=" * 50)
    print("📊 Knowledge Base Loaded:")
    print(f"   • Leadership: {len(chatbot.knowledge['wicys_india']['leadership'])} members")
    print(f"   • Student Chapters: {len(chatbot.knowledge['student_chapters']['indian_universities'])} universities")
    print(f"   • Events: {len(chatbot.knowledge['events']['upcoming'])} upcoming")
    print(f"   • Benefits: {len(chatbot.knowledge['membership']['benefits'])} listed")
    print("=" * 50)
    print("🌐 Open http://localhost:5001 in your browser")
    print("💬 Chatbot ready!")
    print("=" * 50)
    
    app.run(debug=True, port=5002)

