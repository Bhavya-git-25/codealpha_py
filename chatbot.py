def get_reply(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."


def chat():
    print("Chatbot: Type hello, how are you, or bye.")
    while True:
        # ignore capitals, extra spaces and ending punctuation
        message = input("You: ").lower().strip(" ?!.")
        print("Chatbot:", get_reply(message))
        if message == "bye":
            break


chat()def get_reply(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."


def chat():
    print("Chatbot: Type hello, how are you, or bye.")
    while True:
        # ignore capitals, extra spaces and ending punctuation
        message = input("You: ").lower().strip(" ?!.")
        print("Chatbot:", get_reply(message))
        if message == "bye":
            break


chat()