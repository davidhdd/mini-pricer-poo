from pricer import Market, Call, Pricer, bs_call

marche = Market(spot=100, r=0.03, sigma=0.2)
call = Call(strike=100, T=1)
pricer = Pricer(n=200_000, seed=0)

prix_mc = pricer.price(call, marche)
prix_bs = bs_call(marche.spot, call.strike, marche.r, marche.sigma, call.T)

print(f"Call Monte Carlo  : {prix_mc:.4f}")
print(f"Call Black-Scholes: {prix_bs:.4f}")
print(f"Ecart             : {prix_mc - prix_bs:+.4f}")
