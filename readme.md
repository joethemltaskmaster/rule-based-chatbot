# DecodeBot — Rule-Based AI Chatbot

**Project 1 | DecodeLabs AI Engineering Internship**

A pure rule-based chatbot built entirely with Python's `if/elif/else` control flow — no machine learning or NLP models involved. DecodeBot recognizes user intent through keyword/phrase matching and responds with varied, natural-sounding replies.

## Project Origin

This project began as `main.py`, a small proof-of-concept script that used simple `for` loops to match user input against lists of greetings and exit commands. It served as the initial sketch — testing the core idea of matching raw text input to predefined categories and returning a random response.

`app.py` is the final, fully realized version of that idea: it restructures the loop-based matching into a cleaner `if/elif/else` decision flow, introduces a persistent conversation loop, adds input normalization, expands the recognized vocabulary, and layers in more robust handling of edge cases (like empty input). In short, `main.py` was the inspiration and starting point; `app.py` is the finished chatbot.

## Features

- **Continuous conversation loop** — the bot keeps chatting with the user turn after turn until an exit command is given, instead of running once and stopping (as in the original `main.py` prototype).
- **Intent recognition via keyword matching** — user input is matched against three categories:
  - **Greetings** (`hi`, `hello`, `hey`, `hey there`, `yo`, `sup`)
  - **"How are you" style questions** (`how are you`, `how are you doing`, `how's it going`, `how you doing`)
  - **Exit commands** (`bye`, `quit`, `exit`)
- **Input normalization** — every input is lowercased, stripped of leading/trailing whitespace, and stripped of trailing punctuation (`!`, `?`, `.`, `,`) so that `"Hi"`, `"HI "`, `"hi"`, and `"how are you?"` all correctly match their intended category regardless of formatting.
- **Varied, non-repetitive responses** — each intent category has multiple possible replies, and `random.choice()` selects one each time, so conversations feel less robotic and repetitive.
- **Consistent bot persona** — the bot identifies itself as "DecodeBot" in its greeting and sign-off messages, giving it a defined identity and tone.
- **Empty input handling** — if the user presses enter without typing anything, the bot responds with a friendly prompt instead of falling through to a generic fallback or crashing.
- **Graceful fallback handling** — any input that doesn't match a known category is treated as a normal, unrecognized message rather than an error; the bot responds with one of several polite fallback prompts encouraging the user to rephrase.
- **Clean exit flow** — typing `bye`, `quit`, or `exit` prints a randomized farewell message and cleanly breaks out of the loop, ending the program.

## How It Works

1. The bot prints a welcome message identifying itself and explaining how to end the chat.
2. On each loop iteration, it reads raw user input and normalizes it.
3. It checks the normalized input against, in order:
   - Exit commands → say goodbye and break the loop
   - Empty string → prompt the user to say something
   - Greetings → respond with a greeting
   - "How are you" phrases → respond conversationally
   - Anything else → respond with a fallback message
4. The loop repeats until an exit command is entered.

## Getting Started

### Requirements
- Python 3.8 or later
- No external dependencies (see `requirements.txt`)

### Running the Chatbot
```bash
python app.py
```

### Example Interaction
```
DecodeBot: Hi, I'm DecodeBot. Type 'bye', 'quit', or 'exit' to end our chat.
You: hey there
DecodeBot: Hi! What's on your mind?
You: how's it going
DecodeBot: I'm doing great, thanks for asking! How about you?
You: tell me a joke
DecodeBot: Hmm, I didn't quite understand that. Could you rephrase?
You: bye
DecodeBot: See you later!
```

## Project Structure
```
.
├── app.py             # Final chatbot implementation
├── main.py            # Early prototype / inspiration for app.py
├── README.md           # Project documentation (this file)
└── requirements.txt    # Project dependencies
```

## Design Notes / Limitations

- Matching is exact-phrase based (after normalization) rather than fuzzy or substring-based, so inputs must closely match one of the predefined phrases to be recognized as a specific intent.
- There is no memory of prior turns — each input is evaluated independently, with no conversational context or state carried between messages.
- As a rule-based system, DecodeBot's understanding is limited to the categories explicitly programmed into it; it does not learn or generalize beyond its predefined vocabulary.

## Possible Future Improvements
- Add more intent categories (e.g., asking the bot's name, asking for help/commands).
- Use substring or fuzzy matching to catch more phrasings without needing exact matches.
- Track simple conversation state (e.g., remembering the user's name once given).
- Log conversations for review or analysis.
