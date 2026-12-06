# Assignment 2, Question 1
# (M, N) periodic review inventory system, simulated for 12 days.
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q1_inventory.py

# ---------------------------------------------------------------
# Data given in the question
# ---------------------------------------------------------------
M = 12                  # order-up-to level
N = 4                   # review period in days
days = 12

# Index 0 is Day 1, index 11 is Day 12
demand = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]

# Lead times are only known on review days (days 4, 8, 12)
lead_time_on_day = {4: 1, 8: 2, 12: 0}

ordering_cost = 120     # rupees per order
holding_cost = 3        # rupees per unit per day (charged on ending inventory)
shortage_cost = 25      # rupees per unit of lost sales

# ---------------------------------------------------------------
# Simulation
# ---------------------------------------------------------------
inventory = M           # we start Day 1 with 12 units
arrivals = {}           # maps "day number" -> "quantity arriving at the start of that day"

total_ending = 0
total_demand = 0
total_shortage = 0
number_of_orders = 0

print("Day | Received | Begin | Demand | End | Short | Order placed")
print("----+----------+-------+--------+-----+-------+-------------")

for day in range(1, days + 1):
    # 1) Receive any order that is due at the beginning of today
    received = 0
    if day in arrivals:
        received = arrivals[day]
    begin = inventory + received

    # 2) Today's demand
    d = demand[day - 1]
    if d <= begin:
        end = begin - d
        shortage = 0
    else:
        end = 0                 # inventory cannot go below zero
        shortage = d - begin    # the rest of the demand is lost

    # 3) Is today a review day? (every N days)
    order_text = "-"
    if day % N == 0:
        order_quantity = M - end            # order up to M
        lead = lead_time_on_day[day]
        arrival_day = day + lead + 1        # rule given in the question
        arrivals[arrival_day] = order_quantity
        number_of_orders = number_of_orders + 1
        order_text = str(order_quantity) + " units, L = " + str(lead) + " (arrives day " + str(arrival_day) + ")"

    print(f"{day:3d} | {received:8d} | {begin:5d} | {d:6d} | {end:3d} | {shortage:5d} | {order_text}")

    # 4) Update the running totals
    total_ending = total_ending + end
    total_demand = total_demand + d
    total_shortage = total_shortage + shortage

    # 5) Today's ending inventory is tomorrow's starting point
    inventory = end

# ---------------------------------------------------------------
# Part (b): performance measures
# ---------------------------------------------------------------
average_ending = total_ending / days
service_level = (total_demand - total_shortage) / total_demand

cost_orders = number_of_orders * ordering_cost
cost_holding = total_ending * holding_cost
cost_shortage = total_shortage * shortage_cost
total_cost = cost_orders + cost_holding + cost_shortage

print()
print("Sum of ending inventories :", total_ending)
print("Average ending inventory  :", round(average_ending, 4), "units/day")
print("Total demand              :", total_demand)
print("Total lost sales          :", total_shortage)
print("Service level             :", total_demand - total_shortage, "/", total_demand, "=", round(service_level, 4))
print()
print("Ordering cost :", number_of_orders, "orders x", ordering_cost, "=", cost_orders)
print("Holding cost  :", total_ending, "unit-days x", holding_cost, "=", cost_holding)
print("Shortage cost :", total_shortage, "units x", shortage_cost, "=", cost_shortage)
print("TOTAL COST    :", total_cost, "rupees")

# The order placed at the end of day 12 has L = 0, so it arrives on day 13,
# which is outside our 12-day table. We still count it as an order placed.
# If your instructor wants only orders that arrive inside the window,
# the ordering cost would be 2 x 120 and the total would be:
print()
print("Alternative (day-12 order not counted):", total_cost - ordering_cost, "rupees")

