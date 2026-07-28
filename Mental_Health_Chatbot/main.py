from core.chatbot import get_response

while True:
    query = input("You : ")

    if query.lower() == "exit":
        break

    print("Bot :", get_response(query))
