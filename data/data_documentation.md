# Data Documentation
## Public Library Resource Allocation System

---

## 1. Overview

This document contains all simulated data used in the Public Library Resource Allocation System. All data values are realistic estimates based on typical library operations.

---

## 2. Linear Programming (LP) Data

### 2.1 Resource Constraints (Global Parameters)

| Parameter | Value | Unit | Description |
|-----------|-------|------|-------------|
| **L_tot** | 200 | hours | Total librarian-hours available per day |
| **Seats_tot** | 300 | seats | Total study seats available |
| **Computers_tot** | 40 | computers | Total computers available |
| **Books_tot** | 1200 | books | Total books in circulation per day |
| **Budget** | 4000 | currency units | Total daily budget |
| **cost_lh** | 10 | currency/hour | Cost per librarian-hour |

### 2.2 Time Slot Data (10 Slots)

| Slot j | Time Period | u_j (users/hour) | s_req (seats/hour) | c_req (computers/hour) | b_req (books/hour) | x_max (max hours) |
|--------|-------------|------------------|-------------------|------------------------|-------------------|-------------------|
| 1 | 8-9am | 5.0 | 1.6 | 0.2 | 3 | 30 |
| 2 | 9-10am | 6.0 | 1.8 | 0.25 | 4 | 30 |
| 3 | 10-11am | 7.0 | 2.0 | 0.3 | 5 | 30 |
| 4 | 11am-12pm | 6.5 | 1.8 | 0.25 | 4 | 25 |
| 5 | 12-1pm | 4.0 | 1.2 | 0.15 | 2 | 20 |
| 6 | 1-2pm | 4.5 | 1.2 | 0.15 | 2 | 20 |
| 7 | 2-3pm | 6.0 | 1.6 | 0.2 | 3 | 25 |
| 8 | 3-4pm (Quiet) | 5.5 | 1.4 | 0.15 | 2 | 20 |
| 9 | 4-5pm (Quiet) | 5.0 | 1.4 | 0.15 | 2 | 20 |
| 10 | 5-6pm | 4.2 | 1.3 | 0.12 | 1 | 20 |

**Column Definitions:**
- **u_j**: Expected users served per librarian-hour in slot j
- **s_req**: Seats required per librarian-hour in slot j
- **c_req**: Computers required per librarian-hour in slot j
- **b_req**: Books circulated per librarian-hour in slot j
- **x_max**: Maximum librarian-hours that can be allocated to slot j

### 2.3 Policy Constraints

| Constraint | Value | Description |
|------------|-------|-------------|
| **L_minMorning** | 40 | Minimum combined librarian-hours for slots 1-3 (morning) |
| **MinCoverageAfternoon** | 120 | Minimum total users to be served in slots 4-7 (afternoon) |
| **Q_min** | 20 | Minimum combined librarian-hours for slots 8-9 (quiet zones) |

---

## 3. Assignment Problem Data

### 3.1 Problem Description
- **10 Librarians**: L1, L2, L3, ..., L10
- **10 Activities**: A1-A10 (see table below)
- **Objective**: Minimize total assignment cost

### 3.2 Activities

| Activity ID | Activity Name |
|-------------|---------------|
| A1 | Issue Desk |
| A2 | Returns |
| A3 | Digital Lab |
| A4 | Children's Section |
| A5 | Silent Hall |
| A6 | Cataloguing |
| A7 | Research Support |
| A8 | Event Management |
| A9 | Reference Desk |
| A10 | Outreach |

### 3.3 Cost Matrix (10×10)

Cost represents unsuitability/time/training cost (lower is better).

|     | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|-----|----|----|----|----|----|----|----|----|----|----|
| **L1** | 3 | 7 | 9 | 4 | 2 | 8 | 6 | 5 | 4 | 6 |
| **L2** | 5 | 6 | 8 | 5 | 3 | 7 | 5 | 6 | 6 | 5 |
| **L3** | 4 | 8 | 6 | 6 | 7 | 5 | 5 | 4 | 7 | 6 |
| **L4** | 6 | 4 | 7 | 8 | 5 | 6 | 4 | 3 | 8 | 7 |
| **L5** | 7 | 5 | 6 | 5 | 4 | 9 | 6 | 7 | 5 | 4 |
| **L6** | 4 | 6 | 5 | 7 | 3 | 6 | 6 | 5 | 6 | 8 |
| **L7** | 6 | 5 | 4 | 6 | 7 | 6 | 5 | 6 | 3 | 7 |
| **L8** | 5 | 7 | 8 | 4 | 6 | 5 | 7 | 5 | 4 | 6 |
| **L9** | 6 | 4 | 5 | 6 | 7 | 6 | 5 | 6 | 4 | 5 |
| **L10** | 5 | 6 | 7 | 5 | 6 | 4 | 8 | 7 | 6 | 5 |

---

## 4. Transportation Problem Data

### 4.1 Problem Description
- **10 Supply Centers**: S1, S2, S3, ..., S10 (regional book warehouses)
- **10 Branch Libraries**: B1, B2, B3, ..., B10
- **Objective**: Minimize total shipping cost

### 4.2 Supply and Demand

| Supply Center | Supply (books) | Branch Library | Demand (books) |
|---------------|----------------|----------------|----------------|
| S1 | 150 | B1 | 90 |
| S2 | 120 | B2 | 110 |
| S3 | 130 | B3 | 120 |
| S4 | 140 | B4 | 100 |
| S5 | 110 | B5 | 130 |
| S6 | 100 | B6 | 95 |
| S7 | 125 | B7 | 125 |
| S8 | 115 | B8 | 105 |
| S9 | 135 | B9 | 150 |
| S10 | 120 | B10 | 125 |
| **Total** | **1250** | **Total** | **1150** |

**Note**: Total supply (1250) exceeds total demand (1150) by 100 units. A dummy demand node is added to balance the problem.

### 4.3 Transportation Cost Matrix (10×10)

Cost per book unit from supply center i to branch j:

|     | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 |
|-----|----|----|----|----|----|----|----|----|----|----|
| **S1** | 2 | 3 | 4 | 3 | 5 | 3 | 4 | 3 | 6 | 5 |
| **S2** | 3 | 2 | 4 | 5 | 3 | 4 | 5 | 4 | 5 | 6 |
| **S3** | 4 | 3 | 2 | 3 | 4 | 3 | 5 | 4 | 6 | 5 |
| **S4** | 3 | 4 | 3 | 2 | 4 | 3 | 4 | 5 | 6 | 4 |
| **S5** | 5 | 3 | 4 | 4 | 2 | 5 | 4 | 3 | 5 | 6 |
| **S6** | 4 | 4 | 3 | 5 | 5 | 2 | 6 | 4 | 4 | 5 |
| **S7** | 3 | 5 | 4 | 4 | 5 | 6 | 2 | 3 | 5 | 4 |
| **S8** | 4 | 3 | 4 | 5 | 3 | 4 | 5 | 2 | 6 | 5 |
| **S9** | 5 | 4 | 6 | 6 | 5 | 4 | 5 | 6 | 2 | 4 |
| **S10** | 4 | 5 | 5 | 4 | 6 | 5 | 4 | 5 | 3 | 2 |

---

## 5. Data Generation Method

All data in this project are **simulated** using the following principles:

1. **Realistic Ranges**: Values are chosen to reflect typical library operations
2. **Peak Hours**: Morning (slots 1-3) and afternoon (slots 4-7) have higher efficiency
3. **Quiet Zones**: Slots 8-9 represent designated quiet study periods
4. **Resource Ratios**: Seats, computers, and books scale proportionally with service intensity
5. **Cost Matrix**: Assignment costs reflect varying skill matches (range: 2-9)
6. **Transportation**: Costs reflect geographic proximity (diagonal elements are generally lower)
7. **Balanced Problem**: Transportation problem is slightly unbalanced to demonstrate dummy variable handling

---

## 6. Assumptions

1. One librarian-hour serves multiple users (captured by efficiency coefficient u_j)
2. Each time slot requires proportional resources (seats, computers, books)
3. Library operates 10 distinct time periods throughout the day
4. All librarians are qualified for all activities (with varying costs)
5. Book distribution occurs from central/regional warehouses to branches
6. Costs are normalized to comparable units for optimization
7. Teacher approved use of simulated data for project completion

---

## 7. References for Data Validation

- Public library operational guidelines
- Academic library resource planning standards
- Industry benchmarks for library staffing ratios
- Typical library service hours and peak usage patterns

---

**Document Version**: 1.0  
**Last Updated**: December 4, 2025  
**Project**: Operations Research - Library Optimization
