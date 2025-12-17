from collections import defaultdict
from typing import Dict, List

from .models import Trade, MarketPrice, Position, PnLResult


class PortfolioService:
    """
    Service to aggregate trades into positions and compute basic PnL.
    """

    def build_positions(self, trades: List[Trade]) -> Dict[str, Position]:
        """
        Aggregate trades into net positions per instrument.

        Rules:
        - quantity is always positive
        - BUY increases net quantity
        - SELL decreases net quantity
        - average_price is a simple volume-weighted average
        """
        qty_sum = defaultdict(float)
        notional_sum = defaultdict(float)

        for trade in trades:
            direction = 1.0 if trade.side == "BUY" else -1.0
            signed_qty = direction * trade.quantity

            qty_sum[trade.instrument] += signed_qty
            notional_sum[trade.instrument] += signed_qty * trade.price

        positions: Dict[str, Position] = {}

        for instrument, net_qty in qty_sum.items():
            if net_qty != 0:
                avg_price = notional_sum[instrument] / net_qty
            else:
                # Flat position – average price not really meaningful
                avg_price = 0.0

            positions[instrument] = Position(
                instrument=instrument,
                net_quantity=net_qty,
                average_price=avg_price,
            )

        return positions

    def compute_pnl(
        self,
        positions: Dict[str, Position],
        market_prices: Dict[str, MarketPrice],
    ) -> List[PnLResult]:
        """
        Compute PnL per instrument.

        realised_pnl: 0.0 for now (we'll handle closing logic later)
        unrealised_pnl: (current_price - average_price) * net_quantity
        """
        results: List[PnLResult] = []

        for instrument, position in positions.items():
            mp = market_prices.get(instrument)
            if mp is None:
                # No current market price – skip this instrument
                continue

            unrealised = (mp.price - position.average_price) * position.net_quantity
            realised = 0.0
            total = realised + unrealised

            results.append(
                PnLResult(
                    instrument=instrument,
                    realised_pnl=realised,
                    unrealised_pnl=unrealised,
                    total_pnl=total,
                )
            )

        return results
