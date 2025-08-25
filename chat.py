# Gulab's Chatbot
bot_name = "MyChatBot"

# replies of chatbot
replies = {
    "hello": "Hi!",
    "hi": "Hello!",
    "how are you": "I'm fine, thanks!",
    "what is your name": "My name is " + bot_name,
    "bye": "Goodbye!",
    "thank you": "You're welcome!",
}

# Chatbot's main function
def chatbot():
    print("Welcome to " + bot_name + "! Type 'quit' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == "quit":
            print("Bot: Goodbye!")
            break
        elif user_input in replies:
            print("Bot: " + replies[user_input])
        else:
            print("Bot: Sorry, I didn't understand that.")

chatbot()