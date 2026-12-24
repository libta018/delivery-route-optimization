"""Capacitated vehicle routing: 1 depot, 5 customers, solved with PuLP."""
import pulp

DIST = [
    [0, 10, 15, 20, 25, 30],
    [10, 0, 35, 25, 30, 40],
    [15, 35, 0, 30, 20, 50],
    [20, 25, 30, 0, 45, 35],
    [25, 30, 20, 45, 0, 55],
    [30, 40, 50, 35, 55, 0],
]
DEMAND = [0, 5, 10, 8, 7, 6]  # total 36, so at least 3 vehicles of capacity 15
VEHICLES, CAPACITY = 3, 15

nodes = range(len(DIST))
customers = range(1, len(DIST))
arcs = [(i, j) for i in nodes for j in nodes if i != j]

model = pulp.LpProblem("CVRP", pulp.LpMinimize)
x = pulp.LpVariable.dicts("x", arcs, cat="Binary")
# load carried after visiting each customer (also removes disconnected loops)
load = {i: pulp.LpVariable(f"load_{i}", DEMAND[i], CAPACITY) for i in customers}

model += pulp.lpSum(DIST[i][j] * x[i, j] for i, j in arcs)
for k in customers:
    model += pulp.lpSum(x[i, k] for i in nodes if i != k) == 1
    model += pulp.lpSum(x[k, j] for j in nodes if j != k) == 1
model += pulp.lpSum(x[0, j] for j in customers) <= VEHICLES
for i in customers:
    for j in customers:
        if i != j:
            model += load[j] >= load[i] + DEMAND[j] - CAPACITY * (1 - x[i, j])

model.solve(pulp.PULP_CBC_CMD(msg=False))
status = pulp.LpStatus[model.status]
print("Status:", status)
if status != "Optimal":
    raise SystemExit("No valid routes found")

next_stop = {i: j for i, j in arcs if i and x[i, j].value() > 0.5}
starts = [j for j in customers if x[0, j].value() > 0.5]
for n, stop in enumerate(starts, 1):
    route = [0]
    while stop:
        route.append(stop)
        stop = next_stop[stop]
    route.append(0)
    print(f"Vehicle {n}: {' -> '.join(map(str, route))} | load {sum(DEMAND[s] for s in route)}")
print("Total distance:", pulp.value(model.objective))
