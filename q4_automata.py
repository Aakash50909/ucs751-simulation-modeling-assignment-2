# Assignment 2, Question 4
# (a) Moore machine for a parking ticket machine
# (c) Nagel-Schreckenberg traffic cellular automaton
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q4_automata.py

import random

# ===============================================================
# PART (a): Moore machine (outputs are attached to STATES)
# ===============================================================
# Each state remembers how many rupees have been inserted so far.
# q0 = Rs 0, q5 = Rs 5, q10 = Rs 10, q15 = Rs 15, q20 = Rs 20, q25 = Rs 25
# The input alphabet is the coins {5, 10}.

# delta: (current state, coin) -> next state
delta = {
    ("q0", 5): "q5",   ("q0", 10): "q10",
    ("q5", 5): "q10",  ("q5", 10): "q15",
    ("q10", 5): "q15", ("q10", 10): "q20",
    ("q15", 5): "q20", ("q15", 10): "q25",
    # After a pass has been given out the machine is ready for the next customer,
    # so the next coin starts a brand new payment.
    ("q20", 5): "q5",  ("q20", 10): "q10",
    ("q25", 5): "q5",  ("q25", 10): "q10",
}

# lambda: state -> output (this is what makes it a Moore machine)
output = {
    "q0": "nothing",
    "q5": "nothing",
    "q10": "nothing",
    "q15": "nothing",
    "q20": "dispense pass",
    "q25": "dispense pass + return Rs 5",
}

print("PART (a) State transition and output table")
print("State | on Rs 5 | on Rs 10 | Output")
for state in ["q0", "q5", "q10", "q15", "q20", "q25"]:
    print(f"{state:5s} | {delta[(state, 5)]:7s} | {delta[(state, 10)]:8s} | {output[state]}")


def run_machine(coins):
    state = "q0"
    print("  start in q0")
    for coin in coins:
        state = delta[(state, coin)]
        print("  insert Rs", coin, "->", state, "| output:", output[state])


print()
print("Test: coins 5, 5, 10  (total Rs 20)")
run_machine([5, 5, 10])
print("Test: coins 5, 10, 10  (total Rs 25)")
run_machine([5, 10, 10])

# ===============================================================
# PART (c): Nagel-Schreckenberg traffic model
# ===============================================================


def nasch_step(positions, speeds, road_length, vmax, p, forced_dawdle=None, verbose=False):
    """One update of all cars. 'positions' must be sorted from small to large.
    If forced_dawdle is a list of True/False, those decide who dawdles
    (used for the question). Otherwise each car dawdles with probability p."""
    n = len(positions)
    new_speeds = []

    for i in range(n):
        v = speeds[i]

        # Rule 1: Acceleration (speed goes up by 1, but never above vmax)
        v = min(v + 1, vmax)
        after_accel = v

        # Rule 2: Braking (never drive into the car in front)
        ahead = (i + 1) % n                                        # next car on the circle
        gap = (positions[ahead] - positions[i] - 1) % road_length  # empty cells in front
        v = min(v, gap)
        after_brake = v

        # Rule 3: Randomisation (a driver may slow down by 1 for no reason)
        if forced_dawdle is not None:
            dawdles = forced_dawdle[i]
        else:
            dawdles = (random.random() < p)
        if dawdles and v > 0:
            v = v - 1

        if verbose:
            print("  car", i + 1, "at cell", positions[i], ": accelerate ->", after_accel,
                  "| gap =", gap, "-> brake ->", after_brake,
                  "| dawdle?", dawdles, "-> v =", v)
        new_speeds.append(v)

    # Rule 4: Motion (all cars move at the same time, with wrap-around)
    new_positions = []
    for i in range(n):
        new_positions.append((positions[i] + new_speeds[i]) % road_length)

    return new_positions, new_speeds


print()
print("PART (c) One Nagel-Schreckenberg step")
road = 12
vmax = 4
cars = [1, 5, 9]
speed = [3, 2, 4]
print("Before: positions", cars, " speeds", speed)
cars, speed = nasch_step(cars, speed, road, vmax, 0.25,
                         forced_dawdle=[False, True, False], verbose=True)
print("After : positions", cars, " speeds", speed)


# ---------------------------------------------------------------
# Bonus: why randomisation matters (phantom jams)
# ---------------------------------------------------------------
def run_road(p, steps, show_last):
    random.seed(11)
    length = 100
    n_cars = 15                      # density 0.15, which is LOW traffic
    positions = []
    speeds = []
    for i in range(n_cars):
        positions.append(i * (length // n_cars))   # evenly spread out
        speeds.append(0)

    total_speed = 0
    count = 0
    for t in range(steps):
        positions, speeds = nasch_step(positions, speeds, length, vmax, p)

        # nasch_step needs the cars in order, so sort them by position
        pairs = []
        for i in range(n_cars):
            pairs.append((positions[i], speeds[i]))
        pairs.sort()
        positions = []
        speeds = []
        for pair in pairs:
            positions.append(pair[0])
            speeds.append(pair[1])

        if t >= steps - show_last:
            line = ["."] * length
            for i in range(n_cars):
                line[positions[i]] = str(speeds[i])
            print("".join(line))
            total_speed = total_speed + sum(speeds)
            count = count + n_cars
    return total_speed / count


print()
print("Bonus: 100-cell road, 15 cars. Digits are car speeds, dots are empty road.")
print("p = 0 (no randomisation), last 12 steps:")
avg0 = run_road(0.0, 150, 12)
print("average speed =", round(avg0, 3))
print()
print("p = 0.25 (with randomisation), last 12 steps:")
avg1 = run_road(0.25, 150, 12)
print("average speed =", round(avg1, 3))
print("With p = 0 every car ends up at full speed. With p = 0.25 small slowdowns")
print("pile up behind each other and travel backwards as stop-and-go waves.")

