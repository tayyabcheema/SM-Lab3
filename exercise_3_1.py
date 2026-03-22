# exercise_3_1.py
import random

def call_llm(prompt):
    if random.random() < 0.4:
        raise Exception("Provider timeout")
    return f"[AI] {prompt}"

def generate_reply(user_message):
    # ✅ Validate input length
    if len(user_message) > 100:
        return "Error: Message too long (max 100 characters)"

    prompt = f"Answer briefly: {user_message}"

    # ✅ Retry logic (max 3 attempts)
    for attempt in range(3):
        try:
            return call_llm(prompt)
        except Exception as e:
            print(f"Retry {attempt+1} failed:", e)

    return "Error: AI service unavailable"

print(generate_reply("Explain microservices"))