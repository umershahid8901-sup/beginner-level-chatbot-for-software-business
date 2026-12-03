import json
from pathlib import Path

# Load the FAQ file from the same directory as this script.
FAQ_FILE = Path(__file__).with_name("faq.json")

with FAQ_FILE.open("r", encoding="utf-8") as file:
    faq_data = json.load(file)


def chatbot_response(user_input):
    """Return an FAQ answer when one of its keywords appears in the input."""
    user_input = user_input.lower()

    for question, answer in faq_data.items():
        for keyword in question.lower().split():
            if keyword in user_input:
                return answer

    return "🤖 Sorry, I didn't understand that. Can you please rephrase?"


def main():
    print("🤖 Welcome to Rayonix Solutions Chatbot!")
    print("Ask a question about our software services.")
    print("Type 'exit' to end the conversation.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("🤖 Thank you for chatting! Have a great day.")
            break

        if not user_input:
            print("Bot: Please enter a question.")
            continue

        print("Bot:", chatbot_response(user_input))


if __name__ == "__main__":
    main()
