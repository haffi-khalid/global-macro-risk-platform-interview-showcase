from dataclasses import dataclass
from datetime import datetime
from typing import Literal


Side = Literal["BUY", "SELL"]


@dataclass
class Trade:
    trade_id: str
    instrument: str  # e.g. "EURUSD", "UK10Y", "SP500_FUT"
    quantity: float  # positive number
    price: float     # trade price
    side: Side       # "BUY" or "SELL"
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


# Notes:
# - Trade: a single deal done in the market
# - MarketPrice: current market price for an instrument
# - Position: net quantity and average entry price per instrument
# - PnLResult: profit and loss numbers per instrument
