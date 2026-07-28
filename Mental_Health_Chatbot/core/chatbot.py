import json
import random
from pathlib import Path

from rapidfuzz import process
from .llm import ask_llm

# -----------------------------
# Load JSON
# -----------------------------
# Built relative to this file (not the current working directory), so this
# works no matter where the app is launched from.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

# -----------------------------
# Prepare fuzzy search (only once)
# -----------------------------
all_patterns = []
pattern_to_intent = {}

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        if not pattern:
            # Skip empty-string patterns entirely so they can never
            # accidentally match a blank/whitespace query.
            continue
        pattern = pattern.lower()
        all_patterns.append(pattern)
        pattern_to_intent[pattern] = intent


def get_response(query: str) -> str:
    """
    Returns the chatbot response.
    First checks exact match,
    then fuzzy match,
    then falls back to the LLM.
    """

    query = query.lower().strip()

    # If the user sent nothing at all, don't bother matching or
    # calling the LLM - just ask them to say something.
    if not query:
        return "Sorry, I didn't understand you. Could you say that again?"

    # -----------------------------
    # Exact Match
    # -----------------------------
    for intent in data["intents"]:
        patterns = [p.lower() for p in intent["patterns"] if p]

        if query in patterns:
            return random.choice(intent["responses"])

    # -----------------------------
    # Fuzzy Match
    # -----------------------------
    if all_patterns:
        match = process.extractOne(query, all_patterns)

        if match:
            matched_pattern, score, _ = match

            # NOTE: 90 is a strict threshold. Lower it (e.g. 80) if you
            # want more messages to be caught by data.json instead of
            # falling through to the LLM.
            if score >= 90:
                return random.choice(
                    pattern_to_intent[matched_pattern]["responses"]
                )

    # -----------------------------
    # LLM Fallback
    # -----------------------------
    return ask_llm(query)
