"""Valuation multiples and implied value from peers.

* **Equity multiples** (P/E, P/B) use market capitalisation.
* **Enterprise multiples** (EV/EBITDA, EV/EBIT, EV/Sales) use enterprise value =
  market cap + net debt.

Comparable-company analysis applies a peer multiple to the target's metric to get
an implied value; for enterprise multiples it then subtracts net debt to reach
equity value per share.
"""
from __future__ import annotations

from dataclasses import dataclass

ENTERPRISE_METRICS = {"ev_ebitda": "ebitda", "ev_ebit": "ebit", "ev_sales": "revenue"}
EQUITY_METRICS = {"pe": "net_income", "pb": "book_value"}


@dataclass
class Company:
    price: float
    shares: float
    net_debt: float
    ebitda: float
    ebit: float
    net_income: float
    book_value: float
    revenue: float

    def __post_init__(self):
        if self.price <= 0 or self.shares <= 0:
            raise ValueError("price and shares must be positive")

    @property
    def market_cap(self) -> float:
        return self.price * self.shares

    @property
    def enterprise_value(self) -> float:
        return self.market_cap + self.net_debt

    @property
    def eps(self) -> float:
        return self.net_income / self.shares


@dataclass
class Multiples:
    pe: float
    pb: float
    ev_ebitda: float
    ev_ebit: float
    ev_sales: float


def _div(n, d):
    return n / d if d else float("inf")


def compute_multiples(c: Company) -> Multiples:
    ev = c.enterprise_value
    mc = c.market_cap
    return Multiples(
        pe=_div(mc, c.net_income),
        pb=_div(mc, c.book_value),
        ev_ebitda=_div(ev, c.ebitda),
        ev_ebit=_div(ev, c.ebit),
        ev_sales=_div(ev, c.revenue),
    )


def median(values: list[float]) -> float:
    if not values:
        raise ValueError("values must be non-empty")
    s = sorted(values)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2.0


def implied_share_price(metric_value: float, multiple: float, multiple_type: str,
                        shares: float, net_debt: float = 0.0) -> float:
    """Implied per-share value from a peer ``multiple`` applied to ``metric_value``.

    For enterprise multiples (ev_ebitda, ev_ebit, ev_sales): implied EV =
    metric x multiple, then equity = EV - net debt. For equity multiples (pe, pb):
    implied equity = metric x multiple directly.
    """
    if shares <= 0:
        raise ValueError("shares must be positive")
    if multiple_type in ENTERPRISE_METRICS:
        implied_ev = metric_value * multiple
        equity = implied_ev - net_debt
    elif multiple_type in EQUITY_METRICS:
        equity = metric_value * multiple
    else:
        raise ValueError(f"unknown multiple_type {multiple_type!r}")
    return equity / shares
