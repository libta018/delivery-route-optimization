# Vehicle Routing Optimization (Integer Linear Programming)

Plans routes for vehicles of capacity 15 to serve 5 customers from one depot with minimum total distance, using Python and PuLP.

**Result (optimal):** total distance **180** with 3 vehicles.

| Vehicle | Route (0 = depot) | Load |
|---|---|---|
| 1 | 0 → 2 → 0 | 10 |
| 2 | 0 → 4 → 1 → 0 | 12 |
| 3 | 0 → 5 → 3 → 0 | 14 |

**Model:** binary route variables; each customer entered and left once; at most 3 vehicles; load constraints for capacity and to prevent disconnected loops.

Demand is 36, so two vehicles (capacity 30) cannot serve everyone.

```bash
pip install -r requirements.txt
python optimization.py
```
