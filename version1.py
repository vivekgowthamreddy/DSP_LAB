import nltk
from nltk.tokenize import word_tokenize
import random

def greet():
    print("Hey Hi! Nice meeting you")
    print("I am an advanced Python chatbot")
    print(" Type 'bye' to exit\n")


def get_response(user_input):
    responses = {
        "hello": "Hello there! ",
        "hi": "Hi! How can I help you?",
        "how": "I'm doing great! Thanks for asking.",
        "name": "I am a Python NLP-based chatbot.",
        "help": "I can chat, tell jokes, and share quotes!",
        "bye": "Goodbye! Have a great day "
    }

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs ",
        "Why did Python break up with Java? Too many classes ",
        "Why do hackers wear hoodies? To stay anonymous "
    ]

    quotes = [
        "Stay hungry, stay foolish.",
        "Discipline beats motivation.",
        "Silence and consistency build empires."
    ]

    tokens = word_tokenize(user_input.lower())

    for word in tokens:
        if word in responses:
            return responses[word]

        if word == "joke":
            return random.choice(jokes)

        if word == "quote":
            return random.choice(quotes)

    return "Sorry, I couldn't understand that. Try asking for help, joke, or quote."


def bot():
    greet()

    while True:
        user_input = input("You: ")
        reply = get_response(user_input)
        print("Bot:", reply)

        if "bye" in user_input.lower():
            break


bot()
