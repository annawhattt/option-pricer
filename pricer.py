import random
import math


def price_call(S, K, T, r, vol, n=10000):

    """Estimates the price of a European call option by simulating n random futures.

    S = stock price today, K = strike, T = years until option expiry,
    r = interest rate, vol = volatility, n = number of desired simulations."""

    total = 0
    for i in range(n):
        Z = random.gauss(0, 1)
        ST = S * math.exp((r - vol**2 / 2) * T + vol * math.sqrt(T) * Z)
        total = total + max(ST - K, 0)
    average = total / n
    return math.exp(-r * T) * average


print(price_call(S=100, K=100, T=30/365, r=0.03, vol=0.2, n=1000000))