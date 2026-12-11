"""Settings loaded from environment variables (or a local .env file)."""
import os

from dotenv import load_dotenv

load_dotenv()

# Binance keys are optional: public market data (candles) works without them.
BINANCE_API_KEY = os.getenv("BINANCE_API_KEY") or None
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET") or None

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")                     # swing signals
TELEGRAM_SCALPING_CHAT_ID = os.getenv("TELEGRAM_SCALPING_CHAT_ID", "")   # scalping signals
