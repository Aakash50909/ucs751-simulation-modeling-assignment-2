# Assignment 2, Question 2
# Chi-square uniformity test and Runs Up-and-Down independence test.
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q2_prng_tests.py

import math

numbers = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
           0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
N = len(numbers)

# ===============================================================
# PART (a): Chi-square goodness-of-fit test for uniformity
# ===============================================================
print("PART (a) Chi-square test")
print("H0: the numbers are Uniform(0, 1)    H1: they are not")

n_intervals = 4
observed = [0, 0, 0, 0]     # how many numbers fall in each interval

for x in numbers:
    # Interval 0 is [0, 0.25), interval 1 is [0.25, 0.5), and so on.
    index = int(x * n_intervals)
    if index == n_intervals:    # this only happens when x is exactly 1.0
        index = n_intervals - 1
    observed[index] = observed[index] + 1

expected = N / n_intervals      # 20 / 4 = 5 in each interval

chi_square = 0
for i in range(n_intervals):
    part = (observed[i] - expected) ** 2 / expected
    print("Interval", i + 1, " observed =", observed[i], " expected =", expected,
          " (O - E)^2 / E =", round(part, 4))
    chi_square = chi_square + part

critical = 7.815        # chi-square(0.05, 3), given in the question
print("chi-square statistic =", round(chi_square, 4))
print("critical value       =", critical)
if chi_square > critical:
    print("Reject H0")
else:
    print("Fail to reject H0: no evidence against uniformity")

# ===============================================================
# PART (b): Runs up-and-down test for independence
# ===============================================================
print()
print("PART (b) Runs up-and-down test")
print("H0: the numbers are independent    H1: they are not")

# Build the + / - signs by comparing each number with the one before it
signs = []
for i in range(1, N):
    if numbers[i] > numbers[i - 1]:
        signs.append("+")
    else:
        signs.append("-")
print("Signs (", len(signs), "of them ):", " ".join(signs))

# Count the runs: a new run starts whenever the sign changes
runs = 1
for i in range(1, len(signs)):
    if signs[i] != signs[i - 1]:
        runs = runs + 1
print("Number of runs a =", runs)

mean_a = (2 * N - 1) / 3
variance_a = (16 * N - 29) / 90
z0 = (runs - mean_a) / math.sqrt(variance_a)

print("mean of a      = (2N - 1) / 3  =", round(mean_a, 4))
print("variance of a  = (16N - 29) / 90 =", round(variance_a, 4))
print("Z0 = (a - mean) / sqrt(variance) =", round(z0, 4))

z_critical = 1.96
print("critical value z(0.025) =", z_critical)
if abs(z0) > z_critical:
    print("Reject H0")
else:
    print("Fail to reject H0: no evidence against independence")

