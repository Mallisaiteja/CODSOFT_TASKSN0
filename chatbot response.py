def chatbot_response(user_input):
    user_input = user_input.lower()

    # Rule-based responses
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a program, but I'm doing great! How about you?"
    elif "your name" in user_input:
        return "I'm a simple chatbot created to assist you."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a nice day!"
    elif "time" in user_input:
        return "I can't tell the exact time yet, but you can check your system clock!"
    elif "weather" in user_input:
        return "I don't have live weather updates, but it's always a good idea to check a weather app."
    else:
        return "Sorry, I don't understand that. Can you rephrase?"

# Main loop
print("*Chatbot: Hello! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["bye", "goodbye"]:
        print("Chatbot:", chatbot_response(user_input))
        break
    else:
        print("Chatbot:", chatbot_response(user_input))
