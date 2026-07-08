"""
Project 1: Rule-Based AI Chatbot
DecodeLabs - AI Engineering Internship

A pure if/elif/else chatbot (no ML/NLP models).
"""
import random

# Bot persona - gives the chatbot a name and consistent tone
bot_name = "DecodeBot"

# --- Input categories -------------------------------------------------
# Expanded vocabulary: multiple phrasings map to the same intent
greetings = ["hi", "hello", "hey", "hey there", "yo", "sup"]
how_are_you = ["how are you", "how are you doing", "how's it going", "how you doing"]
exit_commands = ["bye", "quit", "exit"]

# One consistent set of responses per category
greeting_responses = [
    f"Hello! {bot_name} here, ready to chat.",
    "Hi! What's on your mind?",
    f"Hey there! I'm {bot_name}, good to see you.",
]
how_are_you_responses = [
    "I'm doing great, thanks for asking! How about you?",
    "All good on my end. How are you?",
    "Feeling sharp today. How's your day going?",
]
fallback_responses = [
    "Hmm, I didn't quite understand that. Could you rephrase?",
    "I'm not sure I follow — try asking me something else.",
    "That one's outside what I know how to respond to yet.",
]
exit_responses = [
    f"Goodbye! {bot_name} signing off.",
    "See you later!",
    "Bye for now — take care!",
]


def normalize(text):
    """Lowercase, strip whitespace, and drop trailing punctuation so
    'Hi', 'HI ', 'hi', and 'how are you?' all match their known phrase."""
    return text.strip().lower().rstrip("!?.,")


def main():
    print(f"{bot_name}: Hi, I'm {bot_name}. Type 'bye', 'quit', or 'exit' to end our chat.")

    while True:
        raw_input_text = input("You: ")
        user_input = normalize(raw_input_text)

        # Check exit commands first so the loop can break immediately
        if user_input in exit_commands:
            print(f"{bot_name}: {random.choice(exit_responses)}")
            break

        # THis to handle empty input as its own edge case rather than falling
        # through to the generic fallback
        elif user_input == "":
            print(f"{bot_name}: You didn't say anything — go ahead, I'm listening.")

        # Nested condition: distinguish a plain greeting from a
        # "how are you" style question for a more natural reply
        elif user_input in greetings:
            print(f"{bot_name}: {random.choice(greeting_responses)}")

        elif user_input in how_are_you:
            print(f"{bot_name}: {random.choice(how_are_you_responses)}")

        # Fallback: unrecognized input is treated as a learning signal,
        # not an error — respond politely instead of crashing/ignoring it
        else:
            print(f"{bot_name}: {random.choice(fallback_responses)}")


# if __name__ == "__main__":
main()