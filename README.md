# BTC GPT Signal Bot

![Python](https://img.shields.io/badge/Python-3.11-blue) ![OpenAI](https://img.shields.io/badge/OpenAI-GPT-purple) ![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4)

An automated BTC/USDT signal bot. It pulls live candles from Binance, runs technical analysis and rule-based filters, asks an OpenAI model to turn the setup into a readable trade idea and publishes it to Telegram channels.

![Signal example](image.png)

## Features

- Candles from Binance on several timeframes: 1m, 15m, 1h, 1d, 1w, 1M
- Indicators: EMA 50 / EMA 200, RSI, MACD (line, signal, histogram)
- Price patterns: bullish / bearish engulfing, volume spikes
- Rule-based filters
  - **swing** entries with multi-timeframe confirmation (W1, D1, H1)
  - **scalping** entries (trend + M1 patterns and volume)
- Structured prompt with context for the model: trend, levels, risk, SL/TP
- GPT produces the signal text: entry idea, stop-loss / take-profit, confidence, comments
- HTML messages to separate Telegram channels for swing and scalping signals
- Retry logic for OpenAI API errors
- Two modes: one-shot analysis (`main.py`) or a long-running watcher (`signal_watcher.py`) that calls the model only when the rules fire

## Pipeline

```
Binance candles ─► indicators & patterns ─► rule filters (swing / scalp)
                                                   │ conditions met
                                                   ▼
                              prompt builder ─► OpenAI ─► Telegram channel
```

## Tech stack

Python 3.11, python-binance, pandas, numpy, `ta`, OpenAI Python SDK, python-telegram-bot 13, Docker.

## Run locally

```bash
git clone https://github.com/prokhorzsk/Trading_signal_bot.git
cd Trading_signal_bot
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # OpenAI key, Telegram bot token and channel IDs
python main.py                     # one analysis + one message
python signal_watcher.py           # continuous mode
```

Add the bot as an admin of the target Telegram channels. Binance API keys are optional — public market data is enough.

### Docker

```bash
cp .env.example .env
docker compose up -d --build
```

## Configuration

| Variable | Description |
|---|---|
| `OPENAI_API_KEY`, `OPENAI_MODEL` | OpenAI credentials and model (default `gpt-4o-mini`) |
| `TELEGRAM_BOT_TOKEN` | Bot token from @BotFather |
| `TELEGRAM_CHAT_ID` | Channel for swing signals |
| `TELEGRAM_SCALPING_CHAT_ID` | Channel for scalping signals |
| `BINANCE_API_KEY`, `BINANCE_API_SECRET` | Optional Binance credentials |

## Project structure

```
main.py                      # one-shot run
signal_watcher.py            # scheduler loop with rule filters
prompt_builder.py            # prompt for the one-shot mode
binance_api/fetch_data.py    # candles from Binance
gpt_analysis/analyze.py      # OpenAI call with retries
telegram_bot/send_signal.py  # message formatting and sending
utils/
  config.py                  # settings from .env
  indicators.py, patterns.py # technical analysis
  multi_tf_fetcher.py        # multi-timeframe data
  rule_filter_swing.py, rule_filter_scalp.py
  prompt_builder_multi_tf.py, prompt_builder_scalp.py
```

## Disclaimer

The project is an engineering demo. Signals are generated automatically and are not financial advice.

## License

MIT — see [LICENSE](LICENSE).
