# Task 1: Rule-Based Chatbot
# File: chatbot.py

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a chatbot, but I'm doing great! How about you?"
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that. Can you rephrase?"

print("CodSoft Chatbot 🤖 (type 'exit' to quit)")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["bye", "exit"]:
        print("Bot:", chatbot_response(user_input))
        break
    else:
        print("Bot:", chatbot_response(user_input)