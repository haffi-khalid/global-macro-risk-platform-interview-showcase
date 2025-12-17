import os
import sys
from datetime import datetime

# Ensure the project root is on the Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from datetime import datetime, timezone
from typing import Dict, List

from fastapi import FastAPI
from pydantic import BaseModel

from app.db import init_db, insert_trade, fetch_all_trades
from app.models import Trade, MarketPrice
from app.services import PortfolioService

app = FastAPI(title="Global Macro Risk & PnL Platform")


from typing import Literal
from pydantic import BaseModel, Field

class TradeIn(BaseModel):
    trade_id: str = Field(..., min_length=1)
    instrument: str = Field(..., min_length=1)
    quantity: float = Field(..., gt=0)   # must be > 0
    price: float = Field(..., gt=0)      # must be > 0
    side: Literal["BUY", "SELL"]         # only these allowed


class TradeOut(BaseModel):
    trade_id: str
    instrument: str
    quantity: float
    price: float
    side: Literal["BUY", "SELL"]
    timestamp: str


class StoreTradeResponse(BaseModel):
    message: str
    trade_id: str


@app.get("/")
def root():
    return {"message": "Go to /docs for the API UI"}


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/trades", response_model=StoreTradeResponse)
def create_trade(t: TradeIn):
    trade = Trade(
        trade_id=t.trade_id,
        instrument=t.instrument,
        quantity=t.quantity,
        price=t.price,
        side=t.side,  # keep simple for now
        timestamp=datetime.now(timezone.utc),
    )
    insert_trade(trade)
    return {"message": "trade stored", "trade_id": t.trade_id}


@app.get("/trades", response_model=List[TradeOut])
def list_trades():
    trades = fetch_all_trades()
    return [
        {
            "trade_id": tr.trade_id,
            "instrument": tr.instrument,
            "quantity": tr.quantity,
            "price": tr.price,
            "side": tr.side,
            "timestamp": tr.timestamp.isoformat(),
        }
        for tr in trades
    ]


@app.get("/positions")
def positions():
    trades = fetch_all_trades()
    svc = PortfolioService()
    pos = svc.build_positions(trades)

    return [
        {
            "instrument": p.instrument,
            "net_quantity": p.net_quantity,
            "average_price": p.average_price,
        }
        for p in pos.values()
    ]


@app.get("/pnl")
def pnl() -> List[Dict]:
    trades = fetch_all_trades()
    svc = PortfolioService()
    positions = svc.build_positions(trades)

    # For now: hard-code market prices (next step we’ll store prices too)
    market_prices = {
        "EURUSD": MarketPrice(
            instrument="EURUSD",
            price=1.15,
            timestamp=datetime.now(timezone.utc),
        )
    }

    results = svc.compute_pnl(positions, market_prices)

    return [
        {
            "instrument": r.instrument,
            "realised_pnl": round(r.realised_pnl, 2),
            "unrealised_pnl": round(r.unrealised_pnl, 2),
            "total_pnl": round(r.total_pnl, 2),
        }
        for r in results
    ]
