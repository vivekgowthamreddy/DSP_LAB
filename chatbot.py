# Simple Keyword-Based Chatbot

def greet():
    print("🤖 Chatbot: Hello! I am your friendly chatbot.")
    print("🤖 Chatbot: Type 'bye' to exit the chat.\n")

def get_response(user_input):
    responses = {
        "hello": "Hello there! 😊",
        "hi": "Hi! How can I help you?",
        "how are you": "I'm doing great! Thanks for asking.",
        "your name": "I am a simple Python chatbot.",
        "help": "I can chat with you using basic keywords.",
        "bye": "Goodbye! Have a great day 👋"
    }

    user_input = user_input.lower()

    for key in responses:
        if key in user_input:
            return responses[key]

    return "Sorry, I didn't understand that. Can you try something else?"

def chatbot():
    greet()

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print("🤖 Chatbot:", response)

        if "bye" in user_input.lower():
            break

# Run chatbot
chatbot()
