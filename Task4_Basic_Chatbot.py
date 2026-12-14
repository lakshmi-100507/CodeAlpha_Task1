Task4_Basic_Chatbot.py

# Basic Rule-Based Chatbot

def chatbot_reply(user_message):

    message = user_message.lower().strip()

    if message == "hello":
        return "Hi!"

    elif message == "hi":
        return "Hello! How can I help you?"

    elif message == "how are you":
        return "I'm fine, thanks!"

    elif message == "what is your name":
        return "I am a Python chatbot."

    elif message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand that."


print("===== BASIC CHATBOT =====")
print("Type 'bye' to exit.")

while True:

    user_message = input("You: ")

    response = chatbot_reply(user_message)

    print("Bot:", response)

    if user_message.lower().strip() == "bye":
        break
