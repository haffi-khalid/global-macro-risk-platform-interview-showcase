Day 1:
- Set up venv and requirements
- Created app structure
- Implemented core domain models
- Implemented PortfolioService (positions + PnL)
- Added first pytest

Next:
- Add a CLI or small script to feed example trades and print PnL
- Start planning a SQLite schema (trades table) and DB layer
- Then add FastAPI layer


Day 2:
- Added SQLite database (app/db.py)
- Created trades table + helper functions
- Updated run_example.py to read/write trades from DB

Next:
- Add more asset types & trades
- Add tests for the DB layer
- Then introduce FastAPI for API access
