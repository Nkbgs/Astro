import chatbot
from audio import speech_input, speech_output


def get_user_input():
    input("Press Enter to start talking...")

    response = speech_input.listen()

    if not response["success"]:
        print("Astro:", response["text"],"\n")
        return None

    user_message = response["text"]
    print("You:", user_message)

    return user_message


def main():
    
    """Run the interactive command-line chat loop for Astro."""
    while True:
        # Text input
        # user_message = input("You: ").strip()

        # Speech input
        user_message = get_user_input()

        if user_message == None:
            continue

        # Exit condition
        if user_message.lower() in ("exit", "quit"):
            print("Astro: Goodbye\n")
            return

        # Handle empty input
        if not user_message:
            print("Astro: Hey you didn't say anything that time\n")
            continue

        response = chatbot.get_response(user_message)

        if response["success"]:
            print("Astro:", response["output"], "\n")
            speech_output.speak(response["output"])
        else:
            print("Astro: error", response["output"], "\n")


if __name__ == "__main__":
    main()
