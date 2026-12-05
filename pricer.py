import numpy as np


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
