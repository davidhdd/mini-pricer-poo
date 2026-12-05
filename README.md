# mini-pricer-poo

Mini pricer de produits dérivés en Python, écrit en programmation orientée objet.
Projet construit pas à pas pour apprendre la POO appliquée au pricing.

## Architecture

| Classe | Rôle |
|---|---|
| `Market` | données de marché : spot, taux sans risque, volatilité |
| `Product` | classe mère : chaque produit doit définir ses `dates()` et son `payoff()` |
| `Call` | call européen, hérite de `Product` |
| `Pricer` | moteur Monte Carlo : simule les trajectoires aux dates du produit et moyenne les payoffs |
| `bs_call` | formule fermée de Black-Scholes, sert de référence |

Le pricer ne connaît aucun produit en particulier : il appelle seulement `produit.dates()` et `produit.payoff(...)`
(polymorphisme). Ajouter un produit revient à écrire une nouvelle classe fille, sans toucher au moteur.

## Modèle

Black-Scholes sous la probabilité risque neutre. Entre deux dates séparées de `dt` :

```
S(t + dt) = S(t) * exp((r - sigma^2 / 2) * dt + sigma * sqrt(dt) * Z),   Z ~ N(0, 1)
```

## Utilisation

```bash
pip install -r requirements.txt
python main.py
pytest
```

Exemple de sortie (spot 100, strike 100, r = 3 %, vol 20 %, 1 an) :

```
Call Monte Carlo  : 9.4267
Call Black-Scholes: 9.4134
```

## Suite prévue

- autocall Athena (rappel annuel, coupon mémoire, barrière de protection)
- grecques par bump (delta, vega) avec les mêmes tirages aléatoires
