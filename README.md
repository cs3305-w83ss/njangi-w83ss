# Njangi Management System

## 1. Project Description

This project implements a simple Njangi Management System for a family group of 12 members.

Each member contributes 5,000 FCFA every week. The beneficiary receives the total contributions after all members have paid.

The system maintains the predetermined beneficiary order and prevents duplicate payments.

## 2. System Requirements

- Python 3.10 or later.
- No external Python libraries required.

## 3. Project Structure

```text
njangi-w83ss/
│
├── src/
│   ├── main.py
│   └── benchmark.py
│
├── tests/
│   └── test_njangi.py
│
├── data/
│   ├── members.csv
│   ├── payments.csv
│   └── SOURCES.md
│
├── docs/
│   ├── HYPOTHESES.md
│   └── diagrams/
│
├── README.md
├── AI_LOG.md
└── ADAPTATION.md
```

## 4. Data Structures Used

The project uses two data structures:

**Array:** Stores member payment statuses and allows direct access using an index.

**Circular Queue:** Maintains the predetermined beneficiary order. After each successful distribution, the current beneficiary moves to the back.

## 5. Main Operations and Complexities

| Operation | Time Complexity |
|---|---|
| Access member by index | O(1) |
| Record payment by known index | O(1) |
| Check payment completion using counter | O(1) |
| Identify next beneficiary | O(1) |
| Rotate beneficiary queue | O(1) |
| Reset payment array | O(n) |

## 6. How to Run the Project

Run the main application:

```bash
python src/main.py
```

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

Run performance measurements:

```bash
python src/benchmark.py
```

## 7. Performance Measurements

The benchmark compares the optimized solution with a naive solution.

The measurements were performed twice, and the average results are shown below.

| Members | Optimized (ms) | Naive (ms) |
|---:|---:|---:|
| 12 | 0.005347 | 0.015731 |
| 120 | 0.027243 | 0.218737 |
| 1,200 | 0.366919 | 30.515106 |

The optimized solution performs better because it avoids repeated payment scans and unnecessary sorting.

## 8. Limitations

- The initial implementation supports a fixed membership list.
- Each member makes one contribution per round.
- Advance payments are not yet supported.
- Member departures and refunds are not yet implemented.
- Beneficiary swaps are not yet supported.

These limitations will be addressed in Part C.

## 9. Data Sources

See `data/SOURCES.md` for information about the dataset and its origin. Synthetic records used for testing must be clearly identified as synthetic.