
import json
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent
DATA = BASE / "assistant_data"
DATA.mkdir(exist_ok=True)

MEMORY = DATA / "ai_memory.json"

def load_memory():
    if MEMORY.exists():
        return json.loads(
            MEMORY.read_text(encoding="utf-8")
        )
    return []

def save_memory(user_message, ai_response):
    memory = load_memory()

    memory.append({
        "timestamp": datetime.now().isoformat(),
        "user": user_message,
        "assistant": ai_response
    })

    MEMORY.write_text(
        json.dumps(memory, indent=4,
                   ensure_ascii=False),
        encoding="utf-8"
    )

def get_context(limit=20):
    memory = load_memory()
    context = []

    for item in memory[-limit:]:
        context.append(
            f"User: {item['user']}\n"
            f"Assistant: {item['assistant']}"
        )

    return "\n\n".join(context)

def clear_memory():
    MEMORY.write_text(
        "[]", encoding="utf-8"
    )
