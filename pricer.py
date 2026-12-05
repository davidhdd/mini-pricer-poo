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

    def payoff(self, paths, r):
        raise NotImplementedError("tous les produits doivent avoir un payoff")
