# Valuation Multiples

[![tests](https://github.com/ayondey47/valuation-multiples/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/valuation-multiples/actions/workflows/tests.yml)

**Comparable-company valuation**: compute the standard multiples — P/E, P/B,
EV/EBITDA, EV/EBIT, EV/Sales — and derive an **implied share price** by applying a
peer multiple to the target's metric. Pure stdlib.

- **Equity multiples** (P/E, P/B) use market cap.
- **Enterprise multiples** (EV/EBITDA, EV/EBIT, EV/Sales) use EV = market cap +
  net debt, and the implied value subtracts net debt to reach equity per share.

## Use it

```bash
python cli.py --demo
python cli.py --imply --ebitda 600 --peer-ev-ebitda 12 --shares 100 --net-debt 1000
```

```python
from multiples import Company, compute_multiples, implied_share_price, median

c = Company(price=50, shares=100, net_debt=1000, ebitda=600, ebit=450,
            net_income=250, book_value=2000, revenue=3000)
m = compute_multiples(c)
print(m.pe, m.ev_ebitda, m.ev_sales)     # 20.0 10.0 2.0

# Apply a peer EV/EBITDA of 12x to value the target:
implied_share_price(c.ebitda, 12.0, "ev_ebitda", shares=c.shares, net_debt=c.net_debt)

# Peer-set median multiple:
median([10.0, 12.0, 9.0])                 # 10.0
```

## Tests

```bash
pytest -q
```

Pin market cap and EV, each multiple, the median helper, and — the key checks —
that applying a company's **own** EV/EBITDA or P/E back to its metric reproduces
its share price (the comps round-trip), plus an implied valuation from a peer
multiple. Python 3.10 / 3.11 / 3.12. Stdlib only.

---

*Part of a valuation / equity-research portfolio by
[Ayon Dey](https://github.com/ayondey47). MIT licensed.*
