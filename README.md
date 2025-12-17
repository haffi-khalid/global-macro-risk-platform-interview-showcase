# Global Macro Risk & PnL Platform (MVP)

A small end-to-end backend system for ingesting trades, aggregating positions, and calculating unrealised PnL for a simple global macro-style portfolio.

This project is intended to demonstrate clean Python design, correct financial logic, and the ability to build a realistic backend service similar to those used in financial services and alternative investment environments.

---

## Overview

The system allows trades to be submitted via a REST API, stored in a relational database, and aggregated into portfolio positions. Unrealised PnL is calculated using a market price snapshot and exposed through the API.

The focus of this MVP is correctness, clarity, and maintainability rather than scale or performance.

---

## Features

- Trade ingestion via REST API
- SQLite-backed persistence layer
- Position aggregation with weighted average pricing
- Unrealised PnL calculation
- Input validation and clear error handling
- Interactive API documentation using Swagger
- Unit tests for core PnL logic

> Realised PnL is intentionally out of scope for this version.

---

## Tech Stack

- Python
- FastAPI + Uvicorn
- SQLite
- Pytest

---

## Project Structure

```text
global-macro-risk-platform/
├── app/
│   ├── models.py        # Domain models (Trade, Position, PnLResult)
│   ├── services.py      # PortfolioService (positions + PnL logic)
│   ├── db.py            # SQLite initialisation and queries
│   └── api/
│       └── main.py      # FastAPI application and endpoints
├── tests/
│   └── test_pnl.py      # Unit tests
├── run_example.py       # Local execution example
├── requirements.txt
└── README.md
```

---

## Setup

### Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

---

## Running the API

```powershell
python -m uvicorn app.api.main:app --reload
```

Once running, the API documentation is available at:

```
http://127.0.0.1:8000/docs
```

---

## Example API Usage

### Create a trade

**POST /trades**

```json
{
  "trade_id": "T200",
  "instrument": "EURUSD",
  "quantity": 25000,
  "price": 1.11,
  "side": "BUY"
}
```

### View portfolio PnL

**GET /pnl**

Returns unrealised PnL based on the current market price snapshot.

---

## Validation Rules

The API enforces basic business rules:

- Quantity must be greater than zero
- Price must be greater than zero
- Side must be either `"BUY"` or `"SELL"`

Invalid inputs return a `422` response with a descriptive validation error.

---

## Testing

Unit tests cover the core position aggregation and PnL calculation logic.

```powershell
pytest
```

---

## Future Improvements

- Persist market prices in the database
- Implement realised PnL and trade close-out logic
- Support short positions and SELL trades
- Add exposure limits per instrument or asset class
- Containerise the service for deployment
