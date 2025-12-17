# Global Macro Risk & PnL Platform (MVP)

A small, end-to-end backend prototype for storing trades, aggregating positions, and calculating PnL for a simple global macro-style portfolio.

Built to demonstrate:
- Python OOP design (domain models + service layer)
- SQL persistence (SQLite)
- REST API (FastAPI)
- Input validation and clean API contracts
- Basic financial domain logic (positions, weighted average price, unrealised PnL)

## What it does

- Store trades via API (`POST /trades`) into SQLite
- Retrieve trades (`GET /trades`)
- Aggregate positions (`GET /positions`)
- Compute unrealised PnL (`GET /pnl`) using a market price snapshot

> Note: realised PnL is currently `0.0` (MVP). Next step is implementing close-out logic and storing market prices in DB.

## Tech stack

- Python
- FastAPI + Uvicorn
- SQLite (local persistence)
- Pytest

## Project structure

```text
global-macro-risk-platform/
├── app/
│   ├── models.py        # Trade, Position, PnLResult
│   ├── services.py      # PortfolioService (positions + PnL)
│   ├── db.py            # SQLite init/insert/fetch
│   └── api/
│       └── main.py      # FastAPI endpoints
├── tests/
│   └── test_pnl.py
├── run_example.py
├── requirements.txt
└── README.md

Setup
1) Create and activate virtual environment

Windows (PowerShell):

python -m venv .venv
.venv\Scripts\Activate.ps1

2) Install dependencies
pip install -r requirements.txt

Run the API
python -m uvicorn app.api.main:app --reload


Open Swagger docs:

http://127.0.0.1:8000/docs

Example API usage
Create a trade

POST /trades

{
  "trade_id": "T200",
  "instrument": "EURUSD",
  "quantity": 25000,
  "price": 1.11,
  "side": "BUY"
}

View portfolio PnL

GET /pnl

Returns unrealised PnL based on current market snapshot.

Next improvements

Store market prices in DB (POST /prices) and use those for PnL

Implement realised PnL (trade close-outs)

Add exposure limits per strategy / asset class

Add more tests (DB layer + API tests)

Dockerfile for easy deployment


3) Make sure `requirements.txt` includes your packages
Run:

```powershell
pip freeze > requirements.txt