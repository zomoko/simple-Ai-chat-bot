import random
import json
import datetime
import re
from typing import Dict, List, Optional

class AIChatBot:
    def __init__(self, name: str = "ChatBot"):
        self.name = name
        self.user_name = "User"
        self.conversation_history = []
        self.knowledge_base = self._initialize_knowledge_base()
        self.personality_traits = {
            "friendly": True,
            "humorous": True,
            "helpful": True,
            "curious": True
        }
        
    def _initialize_knowledge_base(self) -> Dict:
        """Initialize the chatbot's knowledge base"""
        return {
            "greetings": {
                "patterns": [
                    r"hello", r"hi", r"hey", r"greetings", r"good morning", 
                    r"good afternoon", r"good evening"
                ],
                "responses": [
                    "Hello! How can I help you today?",
                    "Hi there! What's on your mind?",
                    "Hey! Great to see you!",
                    "Greetings! How can I assist you?"
                ]
            },
            "farewells": {
                "patterns": [
                    r"bye", r"goodbye", r"see you", r"farewell", r"quit", r"exit"
                ],
                "responses": [
                    "Goodbye! Have a wonderful day!",
                    "See you later! Feel free to chat anytime!",
                    "Farewell! It was nice talking to you!",
                    "Bye! Take care!"
                ]
            },
            "how_are_you": {
                "patterns": [
                    r"how are you", r"how do you feel", r"what's up", r"how's it going"
                ],
                "responses": [
                    "I'm doing great! Thanks for asking!",
                    "I'm functioning perfectly! How about you?",
                    "All systems go! Ready to help!",
                    "I'm excellent! What about you?"
                ]
            },
            "name_questions": {
                "patterns": [
                    r"what is your name", r"who are you", r"what should i call you"
                ],
                "responses": [
                    f"I'm {self.name}! Your friendly AI assistant.",
                    f"You can call me {self.name}!",
                    f"I'm {self.name}, nice to meet you!"
                ]
            },
            "capabilities": {
                "patterns": [
                    r"what can you do", r"what are your features", r"help me", r"what do you do"
                ],
                "responses": [
                    "I can chat with you, answer questions, tell jokes, perform calculations, and more!",
                    "I'm here to have conversations, help with information, and keep you company!",
                    "I can discuss various topics, tell you about myself, and assist with simple tasks!"
                ]
            },
            "jokes": {
                "patterns": [
                    r"tell me a joke", r"make me laugh", r"do you know any jokes"
                ],
                "responses": [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "Why did the scarecrow win an award? He was outstanding in his field!",
                    "What do you call a fake noodle? An impasta!",
                    "Why did the math book look so sad? Because it had too many problems!"
                ]
            },
            "time_questions": {
                "patterns": [
                    r"what time is it", r"current time", r"what's the time"
                ],
                "responses": [
                    f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}",
                    f"It's {datetime.datetime.now().strftime('%I:%M %p')} right now"
                ]
            },
            "date_questions": {
                "patterns": [
                    r"what is today's date", r"current date", r"what's the date today"
                ],
                "responses": [
                    f"Today's date is {datetime.datetime.now().strftime('%B %d, %Y')}",
                    f"It's {datetime.datetime.now().strftime('%A, %B %d, %Y')}"
                ]
            }
        }
    
    def preprocess_input(self, user_input: str) -> str:
        """Clean and preprocess user input"""
        # Convert to lowercase and remove extra whitespace
        cleaned = user_input.lower().strip()
        # Remove punctuation (except for basic sentence structure)
        cleaned = re.sub(r'[^\w\s?]', '', cleaned)
        return cleaned
    
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate simple text similarity"""
        words1 = set(text1.split())
        words2 = set(text2.split())
        
        if not words1 or not words2:
            return 0.0
            
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
    
    def find_best_response(self, user_input: str) -> Optional[str]:
        """Find the best response based on user input"""
        cleaned_input = self.preprocess_input(user_input)
        
        best_match_score = 0
        best_category = None
        
        # Check each category for matches
        for category, data in self.knowledge_base.items():
            for pattern in data["patterns"]:
                # Check for exact pattern matches
                if re.search(pattern, cleaned_input, re.IGNORECASE):
                    similarity = 1.0
                else:
                    # Calculate similarity for non-exact matches
                    similarity = self.calculate_similarity(pattern, cleaned_input)
                
                if similarity > best_match_score:
                    best_match_score = similarity
                    best_category = category
        
        # Return response if good match found
        if best_category and best_match_score > 0.3:
            responses = self.knowledge_base[best_category]["responses"]
            return random.choice(responses)
        
        return None
    
    def handle_math_questions(self, user_input: str) -> Optional[str]:
        """Handle basic math calculations"""
        math_patterns = [
            (r"what is (\d+)\s*([\+\-\*\/])\s*(\d+)", self._perform_basic_math),
            (r"calculate (\d+)\s*([\+\-\*\/])\s*(\d+)", self._perform_basic_math),
            (r"(\d+)\s*([\+\-\*\/])\s*(\d+)", self._perform_basic_math),
        ]
        
        for pattern, handler in math_patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                return handler(match.groups())
        
        return None
    
    def _perform_basic_math(self, groups: tuple) -> str:
        """Perform basic mathematical operations"""
        try:
            num1 = float(groups[0])
            operator = groups[1]
            num2 = float(groups[2])
            
            operations = {
                '+': lambda x, y: x + y,
                '-': lambda x, y: x - y,
                '*': lambda x, y: x * y,
                '/': lambda x, y: x / y if y != 0 else "undefined (division by zero)"
            }
            
            if operator in operations:
                result = operations[operator](num1, num2)
                if isinstance(result, str):
                    return result
                return f"The answer is {result}"
            else:
                return "I don't recognize that mathematical operation."
                
        except ValueError:
            return "I couldn't understand those numbers."
    
    def handle_personal_questions(self, user_input: str) -> Optional[str]:
        """Handle questions about the chatbot itself"""
        personal_patterns = {
            r"who created you": "I was created by a Python developer to demonstrate AI chatbot capabilities!",
            r"where do you live": "I live in the digital world, always ready to chat with you!",
            r"are you human": "No, I'm an AI chatbot, but I'm doing my best to have natural conversations!",
            r"what are you": "I'm an AI chatbot programmed in Python to assist and chat with users!",
            r"how old are you": "I'm as old as this program! But I learn from every conversation.",
        }
        
        for pattern, response in personal_patterns.items():
            if re.search(pattern, user_input, re.IGNORECASE):
                return response
        
        return None
    
    def generate_fallback_response(self, user_input: str) -> str:
        """Generate a response when no specific match is found"""
        fallback_responses = [
            "That's interesting! Tell me more about that.",
            "I'm not sure I understand completely. Could you rephrase that?",
            "That's a great point! What are your thoughts on this?",
            "I'm still learning about that topic. Could you ask me something else?",
            "Fascinating! I'd love to hear more about your perspective.",
            "I see what you're saying. Could you elaborate a bit more?",
        ]
        
        # Analyze input for response customization
        if "?" in user_input:
            return "That's a good question! I'm still learning how to answer that specifically."
        elif any(word in user_input.lower() for word in ["feel", "think", "believe"]):
            return "I appreciate you sharing that! As an AI, I don't have feelings, but I'm here to listen."
        
        return random.choice(fallback_responses)
    
    def get_response(self, user_input: str) -> str:
        """Generate a response to user input"""
        # Add to conversation history
        self.conversation_history.append({"user": user_input, "timestamp": datetime.datetime.now()})
        
        # Try different response strategies in order
        response = self.find_best_response(user_input)
        if response:
            return response
        
        response = self.handle_math_questions(user_input)
        if response:
            return response
        
        response = self.handle_personal_questions(user_input)
        if response:
            return response
        
        # Fallback response
        return self.generate_fallback_response(user_input)
    
    def change_personality(self, trait: str, value: bool):
        """Change chatbot personality traits"""
        if trait in self.personality_traits:
            self.personality_traits[trait] = value
            return f"Changed {trait} to {value}"
        return "Personality trait not found"
    
    def get_conversation_stats(self) -> Dict:
        """Get conversation statistics"""
        return {
            "total_messages": len(self.conversation_history),
            "conversation_duration": (
                self.conversation_history[-1]["timestamp"] - self.conversation_history[0]["timestamp"]
            ).total_seconds() if len(self.conversation_history) > 1 else 0,
            "start_time": self.conversation_history[0]["timestamp"] if self.conversation_history else None
        }
    
    def save_conversation(self, filename: str = "conversation_history.json"):
        """Save conversation history to a file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.conversation_history, f, default=str, indent=2)
            return f"Conversation saved to {filename}"
        except Exception as e:
            return f"Error saving conversation: {e}"
    
    def load_conversation(self, filename: str = "conversation_history.json"):
        """Load conversation history from a file"""
        try:
            with open(filename, 'r') as f:
                self.conversation_history = json.load(f)
            return f"Conversation loaded from {filename}"
        except FileNotFoundError:
            return "No previous conversation found"
        except Exception as e:
            return f"Error loading conversation: {e}"

def main():
    """Main function to run the chatbot"""
    print("🤖 Welcome to the AI ChatBot!")
    print("=" * 50)
    print("I'm your friendly AI assistant. I can:")
    print("- Have conversations")
    print("- Answer questions")
    print("- Tell jokes")
    print("- Perform calculations")
    print("- And much more!")
    print("Type 'quit', 'exit', or 'bye' to end the conversation")
    print("=" * 50)
    
    # Initialize chatbot
    bot = AIChatBot("PyBot")
    
    # Ask for user's name
    user_name = input("What's your name? ").strip()
    if user_name:
        bot.user_name = user_name
        print(f"Nice to meet you, {user_name}!")
    
    print("\nLet's start chatting!\n")
    
    # Main conversation loop
    while True:
        try:
            # Get user input
            user_input = input(f"{bot.user_name}: ").strip()
            
            # Check for exit conditions
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                print(f"{bot.name}: {bot.get_response(user_input)}")
                
                # Show conversation stats
                stats = bot.get_conversation_stats()
                print(f"\n📊 Conversation Statistics:")
                print(f"Total messages: {stats['total_messages']}")
                if stats['conversation_duration'] > 0:
                    print(f"Duration: {stats['conversation_duration']:.1f} seconds")
                
                # Offer to save conversation
                save = input("\nWould you like to save this conversation? (y/n): ").lower()
                if save == 'y':
                    filename = input("Enter filename (or press enter for default): ").strip()
                    if not filename:
                        filename = f"chat_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                    print(bot.save_conversation(filename))
                
                break
            
            # Get and display bot response
            response = bot.get_response(user_input)
            print(f"{bot.name}: {response}")
            
        except KeyboardInterrupt:
            print(f"\n{bot.name}: Goodbye! Thanks for chatting!")
            break
        except Exception as e:
            print(f"{bot.name}: Sorry, I encountered an error. Let's continue our conversation.")
            print(f"Error: {e}")

if __name__ == "__main__":
    main()