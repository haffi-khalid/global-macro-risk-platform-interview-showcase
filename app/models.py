from dataclasses import dataclass
from datetime import datetime
from typing import Literal

# Data models: trades, market prices, positions, PnL
Side = Literal["BUY", "SELL"]


@dataclass
class Trade:
    trade_id: str
    instrument: str
    quantity: float
    price: float
    side: Side
    timestamp: datetime


@dataclass
class MarketPrice:
    instrument: str
    price: float
    timestamp: datetime


@dataclass
class Position:
    instrument: str
    net_quantity: float
    average_price: float


@dataclass
class PnLResult:
    instrument: str
    realised_pnl: float
    unrealised_pnl: float
    total_pnl: float
