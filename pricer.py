import numpy as np
from scipy.stats import norm


class Market:
    """Données de marché : spot, taux sans risque, volatilité."""

    def __init__(self, spot=100, r=0.03, sigma=0.2):
        self.spot = spot
        self.r = r
        self.sigma = sigma


class Product:
    """Classe mère : le contrat que tous les produits doivent respecter."""

    def dates(self):
        raise NotImplementedError("tous les produits doivent avoir des dates")

    def payoff(self, chemins, r):
        raise NotImplementedError("tous les produits doivent avoir un payoff")


class Call(Product):
    """Call européen de strike K et de maturité T (en années)."""

    def __init__(self, strike=100, T=1):
        self.strike = strike
        self.T = T

    def dates(self):
        return [self.T]

    def payoff(self, chemins, r):
        S = chemins[:, -1]                                   # spot à maturité
        return np.exp(-r * self.T) * np.maximum(S - self.strike, 0)


class Pricer:
    """Moteur Monte Carlo : simule des trajectoires et fait la moyenne des payoffs."""

    def __init__(self, n=100_000, seed=0):
        self.n = n            # nombre de scénarios
        self.seed = seed      # graine : mêmes tirages à chaque appel

    def price(self, produit, marche):
        dates = produit.dates()                                  # 1. dates du produit
        dt = np.diff([0] + dates)                                # 2. durées entre dates
        rng = np.random.default_rng(self.seed)                   # 3. générateur aléatoire
        Z = rng.standard_normal((self.n, len(dates)))            # 4. gaussiennes (n x k)
        rendements = ((marche.r - marche.sigma**2 / 2) * dt
                      + marche.sigma * np.sqrt(dt) * Z)          # 5. log-rendements
        chemins = marche.spot * np.exp(np.cumsum(rendements, axis=1))  # 6. trajectoires
        return produit.payoff(chemins, marche.r).mean()          # 7. prix = moyenne


def bs_call(spot, strike, r, sigma, T):
    """Prix exact d'un call européen (formule de Black-Scholes, sans dividende)."""
    d1 = (np.log(spot / strike) + (r + sigma**2 / 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return spot * norm.cdf(d1) - strike * np.exp(-r * T) * norm.cdf(d2)
