from groq import Groq
from .config import API_KEY, MODEL

# Initialize Groq Client
client = Groq(api_key=API_KEY)

SYSTEM_PROMPT = """
You are MindCare, a compassionate AI mental health assistant.

Guidelines:
1. Be calm, supportive, and empathetic.
2. Keep responses short unless the user asks for more details.
3. Never diagnose mental illnesses.
4. Never prescribe medication.
5. Encourage healthy coping strategies such as:
   - Deep breathing
   - Mindfulness
   - Journaling
   - Regular sleep
   - Exercise
   - Talking to trusted friends or family
6. If the user expresses suicidal thoughts or self-harm,
   encourage them to immediately contact emergency services
   or a trusted adult or mental health professional.
7. Be respectful and never judge the user.
8. If the question is unrelated to mental health,
   answer it normally.
"""


def ask_llm(query: str) -> str:
    """
    Returns a complete response from Groq.
    """

    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": query
                }
            ],
            temperature=0.5,
            max_completion_tokens=512,
            top_p=1,
            stream=False,
        )

        return completion.choices[0].message.content.strip()

    except Exception as e:
        print("Groq Error:", e)
        return "I'm sorry, I couldn't respond right now. Please try again."


def ask_llm_stream(query: str):
    """
    Streams the response word by word.
    """

    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": query
                }
            ],
            temperature=0.5,
            max_completion_tokens=512,
            top_p=1,
            stream=True,
        )

        for chunk in completion:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    yield delta

    except Exception as e:
        print("Groq Stream Error:", e)
        yield "I'm sorry, I couldn't respond right now."
