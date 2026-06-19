import pytest

from multiples import Company, compute_multiples, implied_share_price, median


def _co(**ov):
    base = dict(price=50, shares=100, net_debt=1000, ebitda=600, ebit=450,
                net_income=250, book_value=2000, revenue=3000)
    base.update(ov)
    return Company(**base)


def test_market_cap_and_ev():
    c = _co()
    assert c.market_cap == 5000
    assert c.enterprise_value == 6000        # 5000 + 1000 net debt


def test_multiples_math():
    m = compute_multiples(_co())
    assert m.pe == pytest.approx(5000 / 250)
    assert m.pb == pytest.approx(5000 / 2000)
    assert m.ev_ebitda == pytest.approx(6000 / 600)
    assert m.ev_ebit == pytest.approx(6000 / 450)
    assert m.ev_sales == pytest.approx(6000 / 3000)


def test_implied_price_ev_ebitda_roundtrip():
    c = _co()
    m = compute_multiples(c)
    # Applying the company's own EV/EBITDA to its EBITDA reproduces its price.
    implied = implied_share_price(c.ebitda, m.ev_ebitda, "ev_ebitda",
                                  shares=c.shares, net_debt=c.net_debt)
    assert implied == pytest.approx(c.price)


def test_implied_price_pe_roundtrip():
    c = _co()
    m = compute_multiples(c)
    implied = implied_share_price(c.net_income, m.pe, "pe", shares=c.shares)
    assert implied == pytest.approx(c.price)


def test_implied_price_from_peer_multiple():
    c = _co()
    peer_ev_ebitda = 12.0
    implied = implied_share_price(c.ebitda, peer_ev_ebitda, "ev_ebitda",
                                  shares=c.shares, net_debt=c.net_debt)
    expected = (c.ebitda * 12.0 - c.net_debt) / c.shares
    assert implied == pytest.approx(expected)


def test_median_odd_and_even():
    assert median([3, 1, 2]) == 2
    assert median([4, 1, 3, 2]) == pytest.approx(2.5)


def test_median_of_peer_multiples():
    peers = [_co(price=40), _co(price=55), _co(price=70)]
    evs = [compute_multiples(p).ev_ebitda for p in peers]
    assert median(evs) == pytest.approx(compute_multiples(_co(price=55)).ev_ebitda)


def test_validation():
    with pytest.raises(ValueError):
        _co(price=0)
    with pytest.raises(ValueError):
        implied_share_price(100, 10, "ev_ebitda", shares=0)
    with pytest.raises(ValueError):
        implied_share_price(100, 10, "price_to_dreams", shares=10)
    with pytest.raises(ValueError):
        median([])
