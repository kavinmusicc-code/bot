import json
import os
import sys
import requests

from config import API_KEY, API_URL, HISTORY_FILE, MAX_TOKENS, MODEL, SYSTEM_PROMPT


def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return [m for m in data if m.get("role") in {"user", "assistant"}]
        except Exception:
            pass
    return []


def save_history(messages):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"\n[History Save Warning] {e}\n")


def main():
    if not API_KEY:
        print("Error: ANTHROPIC_API_KEY set nahi hai. Jab key ho tab $env:ANTHROPIC_API_KEY='your_key' chalayein.")
        sys.exit(1)

    messages = load_history()
    save_history(messages)

    print("Claude Terminal Bot ready hai. Bahar nikalne ke liye 'exit' ya 'quit' likhein (history reset ke liye '/reset').\n")

    while True:
        try:
            user_input = input("You> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break

        if not user_input:
            continue

        cmd = user_input.lower()
        if cmd in {"exit", "quit"}:
            print("Bye!")
            break

        if cmd == "/reset":
            messages = []
            save_history(messages)
            print("\n[History reset ho gayi]\n")
            continue

        messages.append({"role": "user", "content": user_input})

        payload = {
            "model": MODEL,
            "max_tokens": MAX_TOKENS,
            "system": SYSTEM_PROMPT,
            "messages": messages,
        }
        headers = {
            "x-api-key": API_KEY,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }

        try:
            res = requests.post(API_URL, json=payload, headers=headers, timeout=60)
            res.raise_for_status()
            data = res.json()
            reply_blocks = data.get("content", [])
            reply = "".join(
                block.get("text", "") for block in reply_blocks if block.get("type") == "text"
            )
            messages.append({"role": "assistant", "content": reply})
            save_history(messages)
            print(f"\nBot> {reply}\n")
        except Exception as e:
            messages.pop()
            print(f"\n[Error] {e}\n")


if __name__ == "__main__":
    main()
