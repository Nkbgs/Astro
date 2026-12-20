import chatbot


def main():
    
    """Run the interactive command-line chat loop for Astro."""
    while True:
        user_message = input("You: ").strip()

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
        else:
            print("Astro: error", response["output"], "\n")


if __name__ == "__main__":
    main()
