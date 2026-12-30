import math
import random

S = 100       # the stock price today
K = 100       # strike: the price the option will let you purchase the stock at
T = 30 / 365  # time until option expiry in years (given option length of 30 days)
r = 0.03      # interest rate
vol = 0.2     # volality (jumpiness of stock)
n = 1000      # how many futures to simulate

total = 0
for i in range(n):
    Z = random.gauss(0, 1)
    ST = S * math.exp((r - vol**2 / 2) * T + vol * math.sqrt(T) * Z)
    payoff = max(ST - K, 0)
    total = total + payoff

average = total / n
price = math.exp(-r * T) * average
print(price)