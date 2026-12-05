import numpy as np
import pytest

from pricer import Market, Product, Call, Pricer, bs_call


def test_product_oblige_a_definir_dates_et_payoff():
    p = Product()
    with pytest.raises(NotImplementedError):
        p.dates()
    with pytest.raises(NotImplementedError):
        p.payoff(np.ones((1, 1)), 0.03)


def test_payoff_call():
    chemins = np.array([[90.0], [100.0], [120.0]])
    payoff = Call(strike=100, T=1).payoff(chemins, 0.0)
    assert np.allclose(payoff, [0.0, 0.0, 20.0])


@pytest.mark.parametrize("strike", [80, 100, 120])
def test_monte_carlo_proche_de_black_scholes(strike):
    marche = Market(spot=100, r=0.03, sigma=0.2)
    call = Call(strike=strike, T=1)
    prix_mc = Pricer(n=200_000, seed=1).price(call, marche)
    prix_bs = bs_call(100, strike, 0.03, 0.2, 1)
    assert abs(prix_mc - prix_bs) < 0.1


def test_meme_graine_meme_prix():
    marche, call = Market(), Call()
    assert Pricer(seed=7).price(call, marche) == Pricer(seed=7).price(call, marche)
