import os
import sys
from datetime import datetime

# Add project root to sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from app.models import Trade, MarketPrice
from app.services import PortfolioService

from datetime import datetime

from app.models import Trade, MarketPrice
from app.services import PortfolioService
from app.db import init_db, insert_trade, fetch_all_trades


def seed_example_trades() -> None:
    """
    Insert some example trades into the database.
    In a real system, this would come from a trading system or CSV.
    """
    trades = [
        Trade(
            trade_id="T1",
            instrument="EURUSD",
            quantity=100000,
            price=1.10,
            side="BUY",
            timestamp=datetime.now(),
        ),
        Trade(
            trade_id="T2",
            instrument="EURUSD",
            quantity=50000,
            price=1.12,
            side="BUY",
            timestamp=datetime.now(),
        ),
    ]

    for t in trades:
        insert_trade(t)


def main():
    # ensure db and table
    init_db()

    # seed example trades
    seed_example_trades()

    # load trades
    trades = fetch_all_trades()

    # build positions and compute pnl
    svc = PortfolioService()
    positions = svc.build_positions(trades)

    market_prices = {
        "EURUSD": MarketPrice(
            instrument="EURUSD",
            price=1.15,
            timestamp=datetime.now(),
        )
    }

    pnl_results = svc.compute_pnl(positions, market_prices)

    print("\n=== Trades in DB ===")
    for t in trades:
        print(
            f"{t.trade_id}: {t.side} {t.quantity} {t.instrument} @ {t.price}"
        )

    print("\n=== Portfolio PnL ===")
    for r in pnl_results:
        print(f"Instrument: {r.instrument}")
        print(f"  Realised PnL:   {r.realised_pnl:.2f}")
        print(f"  Unrealised PnL: {r.unrealised_pnl:.2f}")
        print(f"  TOTAL PnL:      {r.total_pnl:.2f}")
        print("-" * 30)


if __name__ == "__main__":
    main()
