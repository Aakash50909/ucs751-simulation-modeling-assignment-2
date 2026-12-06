# Assignment 2, Question 3
# Box-Muller normal variates, Poisson variates, Weibull and Erlang generators.
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q3_variates.py

import math
import random

# The stream of uniform random numbers given in the question
U = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]

# ===============================================================
# PART (a): Box-Muller transform
# ===============================================================
# Z1 = sqrt(-2 ln U1) * cos(2 pi U2)
# Z2 = sqrt(-2 ln U1) * sin(2 pi U2)
# The angle is in RADIANS (Python's math.cos and math.sin expect radians).
print("PART (a) Box-Muller")
u1 = U[0]
u2 = U[1]

radius = math.sqrt(-2 * math.log(u1))
angle = 2 * math.pi * u2

z1 = radius * math.cos(angle)
z2 = radius * math.sin(angle)
print("radius = sqrt(-2 ln", u1, ") =", round(radius, 4))
print("angle  = 2 pi *", u2, "=", round(angle, 4), "radians")
print("Z1 =", round(z1, 4), "  Z2 =", round(z2, 4))

# Scale to N(mean = 50, variance = 64). The standard deviation is sqrt(64) = 8.
mu = 50
sigma = math.sqrt(64)
x1 = mu + sigma * z1
x2 = mu + sigma * z2
print("X1 = 50 + 8 * Z1 =", round(x1, 4))
print("X2 = 50 + 8 * Z2 =", round(x2, 4))

# ===============================================================
# PART (b): Poisson variate by multiplying uniforms
# ===============================================================
# Keep multiplying uniform numbers together. As soon as the product drops
# below exp(-alpha), stop. The number of uniforms used, minus 1, is the answer.
print()
print("PART (b) Poisson with mean 1.5")
alpha = 1.5
threshold = math.exp(-alpha)
print("threshold = exp(-1.5) =", round(threshold, 4))

product = 1
n = 0
next_u = 2          # we start from U(3), which is index 2 in the list
while True:
    u = U[next_u]
    product = product * u
    print("  multiply by U(" + str(next_u + 1) + ") =", u, "-> product =", round(product, 5))
    if product < threshold:
        break
    n = n + 1
    next_u = next_u + 1

print("Product fell below the threshold, so N =", n, "arrivals in the hour")

# ===============================================================
# PART (c): Weibull inverse transform and Erlang convolution
# ===============================================================
# F(x) = 1 - exp(-(x / alpha)^beta)
# Set F(X) = U, solve:   X = alpha * (-ln(1 - U))^(1 / beta)
print()
print("PART (c) Weibull and Erlang")


def weibull(u, alpha, beta):
    return alpha * (-math.log(1 - u)) ** (1 / beta)


# Quick check with example numbers alpha = 10, beta = 2: does F(X) give back U?
a_test = 10
b_test = 2
u_test = 0.5
x_test = weibull(u_test, a_test, b_test)
f_back = 1 - math.exp(-(x_test / a_test) ** b_test)
print("Check: alpha = 10, beta = 2, U = 0.5 -> X =", round(x_test, 4), " F(X) =", round(f_back, 4))


# Erlang-k with rate lambda per phase = sum of k exponential variables.
# Sum of logs = log of the product, so we only need ONE logarithm:
#     X = -(1 / lambda) * ln(U1 * U2 * ... * Uk)
def erlang(k, rate, rng):
    product = 1
    for i in range(k):
        product = product * rng.random()
    return -(1 / rate) * math.log(product)


random.seed(3)
k = 3
rate = 0.5
total = 0
count = 50000
for i in range(count):
    total = total + erlang(k, rate, random)
print("Erlang-3, lambda = 0.5: simulated mean =", round(total / count, 3), " theory k/lambda =", k / rate)

