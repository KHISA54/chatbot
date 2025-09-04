from flask import Flask, render_template, request, jsonify
import random
import re
import math
import datetime
import json

app = Flask(__name__)

class IntelligentChatBot:
    def __init__(self):
        self.user_name = None
        self.conversation_history = []
        self.knowledge_base = {
            'math_functions': {
                'sqrt': math.sqrt,
                'sin': math.sin,
                'cos': math.cos,
                'tan': math.tan,
                'log': math.log,
                'exp': math.exp,
                'factorial': math.factorial,
                'pow': pow,
                'abs': abs
            }
        }

    def solve_math(self, expression):
        """Solve mathematical expressions and problems"""
        try:
            # Clean the expression
            expression = expression.lower().replace('x', '*').replace('÷', '/').replace('×', '*')

            # Handle common math functions
            expression = re.sub(r'sqrt\(([^)]+)\)', r'math.sqrt(\1)', expression)
            expression = re.sub(r'sin\(([^)]+)\)', r'math.sin(\1)', expression)
            expression = re.sub(r'cos\(([^)]+)\)', r'math.cos(\1)', expression)
            expression = re.sub(r'tan\(([^)]+)\)', r'math.tan(\1)', expression)
            expression = re.sub(r'log\(([^)]+)\)', r'math.log(\1)', expression)

            # Safe evaluation
            allowed_chars = set('0123456789+-*/().math sincotan logsqrt e')
            if all(c in allowed_chars or c.isspace() for c in expression):
                result = eval(expression, {"__builtins__": {}, "math": math})
                return f"The answer is: {result}"
            else:
                return "I can solve math problems with numbers, +, -, *, /, (), sqrt, sin, cos, tan, log functions."

        except Exception as e:
            return "I couldn't solve that math problem. Please check your expression and try again."

    def get_general_knowledge(self, query):
        """Handle general knowledge questions"""
        query_lower = query.lower()

        knowledge = {
            'capital': {
                'france': 'Paris',
                'germany': 'Berlin',
                'italy': 'Rome',
                'spain': 'Madrid',
                'japan': 'Tokyo',
                'china': 'Beijing',
                'usa': 'Washington D.C.',
                'uk': 'London',
                'canada': 'Ottawa',
                'australia': 'Canberra'
            },
            'science': {
                'speed of light': '299,792,458 meters per second',
                'gravity': '9.8 m/s² on Earth',
                'atoms': 'smallest unit of matter',
                'dna': 'carries genetic information',
                'photosynthesis': 'plants convert sunlight to energy'
            },
            'programming': {
                'python': 'A high-level programming language',
                'javascript': 'Programming language for web development',
                'html': 'Markup language for web pages',
                'css': 'Style sheet language for web design',
                'sql': 'Language for managing databases'
            }
        }

        for category, items in knowledge.items():
            for key, value in items.items():
                if key in query_lower:
                    return f"About {key}: {value}"

        return None

    def analyze_sentiment(self, text):
        """Basic sentiment analysis"""
        positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'happy', 'love', 'best', 'awesome', 'fantastic']
        negative_words = ['bad', 'terrible', 'awful', 'hate', 'worst', 'sad', 'angry', 'disappointed', 'horrible']

        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)

        if positive_count > negative_count:
            return "positive"
        elif negative_count > positive_count:
            return "negative"
        else:
            return "neutral" 
        # Creative and intelligent responses for general queries
        return self.generate_intelligent_response(user_input)

    def handle_programming_query(self, query):
        """Handle programming-related questions"""
        query_lower = query.lower()

        if 'python' in query_lower:
            return "Python is a versatile programming language. What specific Python topic do you need help with?"
        elif 'javascript' in query_lower:
            return "JavaScript is used for web development. What JavaScript concept do you need help with?"
        elif 'html' in query_lower:
            return "HTML structures web pages. Which HTML topic interests you?"
        elif 'css' in query_lower:
            return "CSS styles websites. What CSS help do you need?"
        else:
            return "I can help with Python, JavaScript, HTML, CSS, and more. What programming topic?"

    def handle_science_query(self, query):
        """Handle science-related questions"""
        query_lower = query.lower()

        science_topics = {
            'physics': "Physics studies matter and energy. What specific physics topic?",
            'chemistry': "Chemistry deals with atoms and molecules. What chemistry question?",
            'biology': "Biology is the study of life. What biology topic?",
            'atom': "Atoms are made of protons, neutrons, and electrons.",
            'gravity': "Gravity attracts objects with mass together."
        }

        for topic, explanation in science_topics.items():
            if topic in query_lower:
                return explanation

        return "I can help with physics, chemistry, biology, and more. What science topic?"

    def generate_intelligent_response(self, user_input):
        """Generate thoughtful responses for general queries"""
        intelligent_responses = [
            "Could you be more specific about what you need?",
            "What exactly would you like to know?",
            "Can you give me more details?",
            "I'm here to help. What do you need?",
            "What specific information are you looking for?"
        ]

        # Add personalization if we know the user's name
        if self.user_name:
            return f"{self.user_name}, " + random.choice(intelligent_responses)
        else:
            return random.choice(intelligent_responses)

    def get_response(self, user_input):
        """Main response generator - ChatGPT-like intelligence"""
        user_input_lower = user_input.lower().strip()

        # Store conversation
        self.conversation_history.append({"user": user_input, "timestamp": datetime.datetime.now()})

        # Name introduction
        name_match = re.search(r'(my name is|i am|i\'m|call me)\s+([a-zA-Z]+)', user_input_lower)
        if name_match:
            self.user_name = name_match.group(2).title()
            return f"Nice to meet you, {self.user_name}! How can I help you today?"

        # Math problems
        if any(op in user_input_lower for op in ['+', '-', '*', '/', 'sqrt', 'sin', 'cos', 'solve']):
            return self.solve_math(user_input)

        # Programming help
        if any(word in user_input_lower for word in ['code', 'programming', 'python', 'javascript', 'html', 'css']):
            return self.handle_programming_query(user_input)

        # Science queries
        if any(word in user_input_lower for word in ['physics', 'chemistry', 'biology', 'science']):
            return self.handle_science_query(user_input)

        # General knowledge
        knowledge_response = self.get_general_knowledge(user_input)
        if knowledge_response:
            return knowledge_response

        # Greetings
        if any(word in user_input_lower for word in ['hello', 'hi', 'hey']):
            if self.user_name:
                return f"Hello {self.user_name}! How can I assist you today?"
            return "Hello! I'm your AI assistant. I can help with math, programming, general knowledge, and more. What would you like to know?"

        # Sentiment analysis
        sentiment = self.analyze_sentiment(user_input)
        if sentiment == 'positive':
            return "I'm glad you're feeling positive! How can I help you today?"
        elif sentiment == 'negative':
            return "I understand you might be feeling down. Is there something I can help you with?"

        # Default intelligent response
        return self.generate_intelligent_response(user_input)


# Create bot instance
ai_bot = IntelligentChatBot()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_text():
    user_input = request.json.get('text', '').strip()

    if not user_input:
        return jsonify({'error': 'Please enter a message'})

    # Get AI response
    bot_response = ai_bot.get_response(user_input)

    return jsonify({
        'result': bot_response,
        'user_input': user_input
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)