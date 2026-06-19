"""Valuation multiples CLI.

    python cli.py --demo
    python cli.py --imply --ebitda 600 --peer-ev-ebitda 12 --shares 100 --net-debt 1000
"""
from __future__ import annotations

import argparse

from multiples import Company, compute_multiples, implied_share_price


def _print(c):
    m = compute_multiples(c)
    print("=== Valuation multiples ===")
    print(f"  Market cap:       {c.market_cap:12,.0f}")
    print(f"  Enterprise value: {c.enterprise_value:12,.0f}")
    print(f"  P/E:        {m.pe:7.2f}x")
    print(f"  P/B:        {m.pb:7.2f}x")
    print(f"  EV/EBITDA:  {m.ev_ebitda:7.2f}x")
    print(f"  EV/EBIT:    {m.ev_ebit:7.2f}x")
    print(f"  EV/Sales:   {m.ev_sales:7.2f}x")
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Valuation multiples & comps")
    parser.add_argument("--imply", action="store_true",
                        help="imply a share price from a peer EV/EBITDA")
    parser.add_argument("--ebitda", type=float)
    parser.add_argument("--peer-ev-ebitda", type=float)
    parser.add_argument("--shares", type=float)
    parser.add_argument("--net-debt", type=float, default=0.0)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        _print(Company(price=50, shares=100, net_debt=1000, ebitda=600, ebit=450,
                       net_income=250, book_value=2000, revenue=3000))
        return
    if args.imply and None not in (args.ebitda, args.peer_ev_ebitda, args.shares):
        px = implied_share_price(args.ebitda, args.peer_ev_ebitda, "ev_ebitda",
                                 shares=args.shares, net_debt=args.net_debt)
        print(f"Implied share price (EV/EBITDA {args.peer_ev_ebitda:.1f}x): {px:.2f}")
        return
    parser.print_help()


if __name__ == "__main__":
    main()
