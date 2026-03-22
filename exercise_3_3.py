# exercise_3_3.py
import os

def load_config():
    config = {
        "model": os.getenv("MODEL", "default-model"),
        "temperature": os.getenv("TEMPERATURE"),
        "max_tokens": os.getenv("MAX_TOKENS")
    }

    # ✅ Convert types with defaults
    try:
        config["temperature"] = float(config["temperature"]) if config["temperature"] else 0.7
    except:
        config["temperature"] = 0.7

    try:
        config["max_tokens"] = int(config["max_tokens"]) if config["max_tokens"] else 200
    except:
        config["max_tokens"] = 200

    # ✅ Validate temperature
    if not (0 <= config["temperature"] <= 2):
        raise ValueError("Temperature must be between 0 and 2")

    return config

print(load_config())