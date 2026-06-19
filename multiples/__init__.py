"""Valuation multiples and comparable-company analysis: compute P/E, EV/EBITDA,
EV/EBIT, EV/Sales, and P/B for a company, and derive an implied share price from
peer multiples."""

from .model import (
    Company,
    Multiples,
    compute_multiples,
    implied_share_price,
    median,
)

__all__ = ["Company", "Multiples", "compute_multiples", "implied_share_price", "median"]
