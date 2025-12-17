from pathlib import Path
from contextlib import contextmanager
from typing import Iterator, List
import sqlite3
from datetime import datetime

from .models import Trade


# Path to the SQLite database file
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "trades.db"


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    """
    Context manager that returns a SQLite connection
    and makes sure it's committed and closed properly.
    """
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    """
    Create the trades table if it does not already exist.
    """
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS trades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trade_id TEXT UNIQUE,
                instrument TEXT NOT NULL,
                quantity REAL NOT NULL,
                price REAL NOT NULL,
                side TEXT NOT NULL,
                timestamp TEXT NOT NULL
            );
            """
        )


def insert_trade(trade: Trade) -> None:
    """
    Insert or replace a single trade in the database.
    """
    with get_connection() as conn:
        conn.execute(
            """
            INSERT OR REPLACE INTO trades
                (trade_id, instrument, quantity, price, side, timestamp)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (
                trade.trade_id,
                trade.instrument,
                float(trade.quantity),
                float(trade.price),
                trade.side,
                trade.timestamp.isoformat(),
            ),
        )


def fetch_all_trades() -> List[Trade]:
    """
    Fetch all trades from the database as Trade objects.
    """
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT trade_id, instrument, quantity, price, side, timestamp
            FROM trades
            ORDER BY id ASC;
            """
        ).fetchall()

    trades: List[Trade] = []
    for trade_id, instrument, quantity, price, side, ts in rows:
        trades.append(
            Trade(
                trade_id=trade_id,
                instrument=instrument,
                quantity=float(quantity),
                price=float(price),
                side=side,
                timestamp=datetime.fromisoformat(ts),
            )
        )
    return trades
