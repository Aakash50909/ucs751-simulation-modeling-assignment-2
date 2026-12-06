# Assignment 2, Question 5
# (a) Batch means confidence interval
# (b) Antithetic variates demonstration
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q5_batch_av.py

import math
import random

# ===============================================================
# PART (a): 95% confidence interval from batch means
# ===============================================================
print("PART (a) Batch means")
batch_means = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
k = len(batch_means)
t_value = 2.365          # t(7, 0.975), given in the question

# Step 1: grand mean of the batch means
grand_mean = sum(batch_means) / k

# Step 2: sample variance of the batch means (divide by k - 1)
sum_squares = 0
for b in batch_means:
    sum_squares = sum_squares + (b - grand_mean) ** 2
variance = sum_squares / (k - 1)
std_dev = math.sqrt(variance)

# Step 3: standard error and half-width
std_error = std_dev / math.sqrt(k)
half_width = t_value * std_error

lower = grand_mean - half_width
upper = grand_mean + half_width

print("grand mean            =", round(grand_mean, 4))
print("sum of squared dev.   =", round(sum_squares, 4))
print("sample variance s^2   =", round(variance, 5))
print("sample std dev s      =", round(std_dev, 5))
print("standard error s/sqrt(k) =", round(std_error, 5))
print("half-width t * SE     =", round(half_width, 4))
print("95% CI = (", round(lower, 4), ",", round(upper, 4), ")")

# ===============================================================
# PART (b): Antithetic variates demonstration
# ===============================================================
# We estimate E[exp(U)] where U is Uniform(0, 1). The true answer is e - 1.
# The function exp(u) is increasing in u, so U and 1 - U give negatively
# correlated results. That is exactly when antithetic variates help.
print()
print("PART (b) Antithetic variates: estimating E[exp(U)] = e - 1 =", round(math.e - 1, 5))
random.seed(5)
pairs = 100000


def correlation(xs, ys):
    n = len(xs)
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    sxy = 0
    sxx = 0
    syy = 0
    for i in range(n):
        sxy = sxy + (xs[i] - mean_x) * (ys[i] - mean_y)
        sxx = sxx + (xs[i] - mean_x) ** 2
        syy = syy + (ys[i] - mean_y) ** 2
    return sxy / math.sqrt(sxx * syy)


def variance_of(values):
    mean = sum(values) / len(values)
    total = 0
    for v in values:
        total = total + (v - mean) ** 2
    return total / (len(values) - 1)


# Method 1: independent pairs  (X1 from U1, X2 from U2)
x1_ind = []
x2_ind = []
avg_ind = []
for i in range(pairs):
    a = math.exp(random.random())
    b = math.exp(random.random())
    x1_ind.append(a)
    x2_ind.append(b)
    avg_ind.append((a + b) / 2)

# Method 2: antithetic pairs  (X1 from U, X2 from 1 - U)
x1_av = []
x2_av = []
avg_av = []
for i in range(pairs):
    u = random.random()
    a = math.exp(u)
    b = math.exp(1 - u)
    x1_av.append(a)
    x2_av.append(b)
    avg_av.append((a + b) / 2)

var_single = variance_of(x1_ind)          # this is sigma^2
rho_ind = correlation(x1_ind, x2_ind)
rho_av = correlation(x1_av, x2_av)

print("Estimate with independent pairs :", round(sum(avg_ind) / pairs, 5))
print("Estimate with antithetic pairs  :", round(sum(avg_av) / pairs, 5))
print()
print("sigma^2 (variance of one run)         :", round(var_single, 5))
print("correlation, independent pairs        :", round(rho_ind, 4))
print("correlation, antithetic pairs         :", round(rho_av, 4))
print("Var of pair average, independent      :", round(variance_of(avg_ind), 6))
print("Var of pair average, antithetic       :", round(variance_of(avg_av), 6))
print("Formula (sigma^2 / 2)(1 + rho), antithetic :", round(var_single / 2 * (1 + rho_av), 6))
print("Variance reduction factor             :", round(variance_of(avg_ind) / variance_of(avg_av), 1), "times smaller")

