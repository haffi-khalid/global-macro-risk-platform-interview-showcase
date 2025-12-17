import os
import sys
from datetime import datetime

# Ensure the project root is on the Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from app.models import Trade, MarketPrice
from app.services import PortfolioService


from datetime import datetime

from app.models import Trade, MarketPrice
from app.services import PortfolioService


def test_simple_pnl_positive():
    svc = PortfolioService()

    trades = [
        Trade(
            trade_id="T1",
            instrument="EURUSD",
            quantity=100_000,
            price=1.10,
            side="BUY",
            timestamp=datetime.utcnow(),
        ),
        Trade(
            trade_id="T2",
            instrument="EURUSD",
            quantity=50_000,
            price=1.12,
            side="BUY",
            timestamp=datetime.utcnow(),
        ),
    ]

    positions = svc.build_positions(trades)

    market_prices = {
        "EURUSD": MarketPrice(
            instrument="EURUSD",
            price=1.15,
            timestamp=datetime.utcnow(),
        )
    }

    results = svc.compute_pnl(positions, market_prices)

    assert len(results) == 1
    eurusd = results[0]
    assert eurusd.instrument == "EURUSD"
    assert eurusd.total_pnl > 0
