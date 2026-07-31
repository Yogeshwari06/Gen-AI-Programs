# Ex 3 — Conversational AI Chatbot (DialoGPT)

**Aim:** Build a multi-turn chatbot that retains dialogue context using
`microsoft/DialoGPT-medium`.

## Run
```bash
pip install -r requirements.txt
python chatbot.py
```
Type messages at the `>> User:` prompt; type `quit` to exit.

## Expected Output (from lab manual)
```
>> User: Hi, how are you?
Bot: I'm doing great, thanks for asking! How about you?
>> User: What can you help me with?
Bot: I can chat with you about almost anything - just ask away!
```
> Note: this script is interactive (`input()`), so it cannot be run
> non-interactively/headless without modification (e.g. hardcoding a list
> of turns) — see `chatbot_scripted.py` for a non-interactive demo version.
