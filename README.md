# gate-agent ✈️

> Ask in plain English. Get the best flight deals instantly.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.3-1C3C3C?style=flat&logo=chainlink&logoColor=white)
![Claude AI](https://img.shields.io/badge/Claude_AI-Sonnet-D97757?style=flat&logo=anthropic&logoColor=white)
![SerpApi](https://img.shields.io/badge/SerpApi-Google_Flights-4285F4?style=flat&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## What it does

gate-agent is an AI-powered flight search tool that accepts natural language queries and finds the best deals in seconds. It uses a LangChain agent backed by Claude to interpret your request, fetches live flight data from Google Flights via SerpApi, and scores every result by price, stops, and duration. The top 3 deals are returned in a clean, readable terminal table — no forms, no filters, just plain English.

---

## Demo

```
$ python main.py

✈  gate-agent — Ask me for flights in plain English.
   Type 'quit' to exit.

You: cheapest flight from SEA to AMS on 2026-06-30

┏━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━┓
┃ #  ┃ Airline         ┃ Price   ┃ Stops ┃ Duration ┃ Departs ┃ Arrives ┃
┡━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━┩
│ 1  │ KLM             │  $612   │   1   │  10h 45m │  7:00am │  4:45pm │
│ 2  │ Icelandair      │  $689   │   1   │  12h 20m │ 10:15am │ 10:35pm │
│ 3  │ Lufthansa       │  $741   │   1   │  11h 55m │  6:30am │  6:25pm │
└────┴─────────────────┴─────────┴───────┴──────────┴─────────┴─────────┘
```

---

## How it works

```
User Query
    │
    ▼
LangChain Agent (Claude)
    │  Parses origin, destination, date
    ▼
SerpApi → Google Flights
    │  Returns raw flight listings
    ▼
Score & Rank
    │  Weighted scoring: price + stops + duration
    ▼
Top 3 Deals → Rich Table Output
```

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| LangChain | Agent framework & tool orchestration |
| Claude (`claude-sonnet-4-20250514`) | LLM reasoning & query parsing |
| SerpApi | Live Google Flights data |
| Rich | Terminal table formatting |

---

## Getting Started

### Prerequisites

- Python 3.11+
- A [SerpApi](https://serpapi.com) API key (free tier available)
- An [Anthropic](https://console.anthropic.com) API key

### Setup

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/gate-agent.git
cd gate-agent

# 2. Create your environment file
cat > .env << EOF
SERPAPI_API_KEY=your_serpapi_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
EOF

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the agent
python main.py
```

---

## Example Queries

```
"cheapest flight from SEA to AMS on 2026-06-30"
"flights from New York to Tokyo next Friday"
"find me a one-way from SFO to LHR on July 4th"
"best deal from Chicago to Paris in late August"
"flights from LAX to CDG departing 2026-07-15"
```

---

## Project Structure

```
gate-agent/
├── main.py                     # Entry point & REPL loop
├── requirements.txt
├── .env                        # API keys (not committed)
├── agent/
│   ├── flight_agent.py         # LangChain agent setup
│   └── tools.py                # Flight search tool definition
├── services/
│   └── serpapi_service.py      # SerpApi integration
└── utils/
    └── formatter.py            # Rich table formatting
```

---

## Roadmap

- [ ] Add round trip support
- [ ] Add price trend analysis
- [ ] Add Streamlit web UI
- [ ] Add email alerts for price drops

---

## License

[MIT](LICENSE) — free to use, modify, and distribute.
