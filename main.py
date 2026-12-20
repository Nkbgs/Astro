import chatbot

def main():

    while True:

        user_message = input("You: ").strip()

        # Exit code
        if user_message.lower() in ("exit", "quit"):
            print("Astro: Goodbye\n")
            return

        #Empty input
        if not user_message:
            print("Astro: Hey you didn't say anything that time\n")
            continue

        #Generate response
        response = chatbot.get_response(user_message)

        #Check if result is success
        if response["success"]:
            print("Astro: ", response["output"], "\n")
        else:
            print("Astro: error ", response["output"], "\n")

if __name__ == "__main__":
    main()