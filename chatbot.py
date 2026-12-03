# AI Chatbot with Memory
# Remembers user name, preferences & conversation history

class Chatbot:
    def __init__(self):
        self.memory = {}
        self.history = []
    
    def chat(self, user_input):
        text = user_input.lower()
        self.history.append(f"You: {user_input}")
        
        # Remember name
        if "my name is" in text:
            name = user_input.split("my name is")[-1].strip()
            self.memory["name"] = name
            response = f"Nice to meet you, {name}! I'll remember you."
        
        # Recall name
        elif "what is my name" in text:
            name = self.memory.get("name", None)
            if name:
                response = f"Your name is {name}, of course I remember!"
            else:
                response = "I don't know your name yet. Tell me with 'my name is...'"
        
        # Remember favourite
        elif "i like" in text:
            fav = user_input.split("i like")[-1].strip()
            self.memory["likes"] = fav
            response = f"Got it, you like {fav}. Noted!"
        
        elif "what do i like" in text:
            fav = self.memory.get("likes", None)
            response = f"You like {fav}!" if fav else "You haven't told me what you like yet."
        
        elif "hello" in text or "hi" in text:
            name = self.memory.get("name", "friend")
            response = f"Hello {name}! How can I help you today?"
        
        elif "bye" in text:
            response = "Goodbye! I will remember our chat next time."
        
        else:
            response = "Interesting! Tell me more about that."
        
        self.history.append(f"Bot: {response}")
        return response

# Demo
bot = Chatbot()
print(bot.chat("Hello"))
print(bot.chat("My name is Emuerhi"))
print(bot.chat("I like football"))
print(bot.chat("What is my name?"))
print(bot.chat("What do I like?"))
print(bot.chat("Bye"))
print("\n--- Conversation History ---")
for line in bot.history:
    print(line)