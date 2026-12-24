# Task 4: Delivery Route Optimization

**EliteTech Data Science Internship** · Author: Mohammed Talib

Finds the shortest delivery routes from one depot to 5 customers with limited vehicle capacity, using integer linear programming in Python (PuLP).

## Problem

- **Decision:** which roads each route uses
- **Objective:** minimise total distance
- **Constraints:** each customer visited once, vehicle limit, capacity limit

## Results

| Vehicles × capacity | Feasible | Total distance |
|---|---|---|
| 2 × 15 | No (demand is 36) | - |
| 3 × 15 | Yes | 180 |
| 4 × 15 | Yes | 180 (only 3 used) |
| 2 × 20 | Yes | 160 (about 11% less) |

## Why it is useful

Delivery businesses can test how fleet size and vehicle capacity affect distance before spending money.

## Limitations

A small example with made-up distances and demand. Vehicle costs and time windows are not included.

## Run

```bash
pip install -r requirements.txt
jupyter notebook Task-4_Optimization.ipynb
```

