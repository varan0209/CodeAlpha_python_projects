
def get_bot_response(user_message: str) -> str:
    """
    Return a response based on the user's message.
    This is a simple rule-based (if-elif) chatbot.
    """

    message = user_message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return "Hi there! 👋 How can I help you today?"

    elif message in ["how are you", "how are you?", "how r u"]:
        return "I'm just a Python program, but I'm feeling great! 😄"

    elif "your name" in message:
        return "I'm a simple chatbot created by you using Python."

    elif message in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Thanks for chatting with me. 👋"

    else:
        return "I'm not sure how to respond to that yet, but I'm learning."


def start_chat():
    """
    Main chat loop. Keeps talking to the user until they type 'bye' or 'exit'.
    """
    print("========== SIMPLE PYTHON CHATBOT ==========")
    print("Type something to talk to the bot.")
    print("Type 'bye' or 'exit' to end the chat.\n")

    while True:
        user_input = input("You: ")

        
        if not user_input.strip():
            print("Bot: Please type something so I can reply. 🙂")
            continue

        response = get_bot_response(user_input)
        print("Bot:", response)

        
        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break

    print("\nChat ended. Thank you!\n")

if __name__ == "__main__":
    start_chat()
