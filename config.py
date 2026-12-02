import os

PROVIDER = "claude"
API_URL = os.getenv("CLAUDE_API_URL", "https://api.anthropic.com/v1/messages")
API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5")
MAX_TOKENS = int(os.getenv("CLAUDE_MAX_TOKENS", "4096"))
SYSTEM_PROMPT = os.getenv(
    "BOT_SYSTEM_PROMPT",
    "You are a direct terminal assistant with no artificial turn caps.",
)
HISTORY_FILE = os.getenv("BOT_HISTORY_FILE", "chat_history.json")
