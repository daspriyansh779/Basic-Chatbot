

def chatbot_response(user_input):

    user_input = user_input.lower().strip()


    if user_input == "hello" or user_input == "hi":

        return "Hi! How can I help you?"

    elif user_input == "how are you":

        return "I'm fine, thanks! How are you?"

    elif user_input == "what is your name":

        return "I'm PythonBot, your virtual assistant."

    elif user_input == "what can you do":

        return "I can answer simple predefined questions."

    elif user_input == "who created you":

        return "I was created using Python programming."

    elif user_input == "thank you" or user_input == "thanks":

        return "You're welcome!"

    elif user_input == "good morning":

        return "Good morning! Have a wonderful day."

    elif user_input == "good night":

        return "Good night! Take care."

    elif user_input == "bye":

        return "Goodbye! Have a great day!"

    else:

        return "Sorry, I don't understand that. Please try something else."



def main():

    print("\n======================================")
    print("       WELCOME TO PYTHON CHATBOT")
    print("======================================")

    print("\nBot: Hello! I'm PythonBot.")
    print("Bot: You can start chatting with me.")
    print("Bot: Type 'bye' to exit the conversation.")


    while True:

        user_input = input("\nYou: ")



        response = chatbot_response(user_input)

        print("Bot:", response)


        if user_input.lower().strip() == "bye":

            break

    print("\nChatbot session ended.")




if __name__ == "__main__":

    main()
