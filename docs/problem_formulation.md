# Mathematical Formulation
## Public Library Resource Allocation System

---

## Problem Statement

The **Public Library Resource Allocation System** optimizes allocation of limited library resources (books, computers, study seats, and librarian working hours) across 10 peak time-slots to maximize total student service capacity while respecting resource limits and service-level constraints. 

Additionally, the system:
1. Assigns librarians to activities optimally (Assignment Problem)
2. Plans efficient distribution of books from central warehouses to branch libraries (Transportation Problem)

---

## Motivation

Public libraries face the challenge of serving maximum users with limited resources. During peak hours, libraries experience:
- **Overcrowding** in study areas
- **Computer shortages** for digital access
- **Insufficient staff** coverage across departments
- **Inefficient book distribution** from central warehouses to branches

This system provides data-driven optimization to maximize service quality while minimizing costs.

---

# PROBLEM 1: Linear Programming (Simplex Method)

## 1.1 Decision Variables (10 variables)

Let **x_j** = librarian-hours allocated to time slot j, where j = 1, 2, ..., 10

| Variable | Description |
|----------|-------------|
| x₁ | Librarian-hours allocated to Slot 1 (8-9am) |
| x₂ | Librarian-hours allocated to Slot 2 (9-10am) |
| x₃ | Librarian-hours allocated to Slot 3 (10-11am) |
| x₄ | Librarian-hours allocated to Slot 4 (11am-12pm) |
| x₅ | Librarian-hours allocated to Slot 5 (12-1pm) |
| x₆ | Librarian-hours allocated to Slot 6 (1-2pm) |
| x₇ | Librarian-hours allocated to Slot 7 (2-3pm) |
| x₈ | Librarian-hours allocated to Slot 8 (3-4pm Quiet) |
| x₉ | Librarian-hours allocated to Slot 9 (4-5pm Quiet) |
| x₁₀ | Librarian-hours allocated to Slot 10 (5-6pm) |

---

## 1.2 Objective Function

**Maximize total users served:**

$$
\text{Maximize } Z = \sum_{j=1}^{10} u_j \cdot x_j
$$

Expanded form:
$$
\text{Maximize } Z = 5.0x_1 + 6.0x_2 + 7.0x_3 + 6.5x_4 + 4.0x_5 + 4.5x_6 + 6.0x_7 + 5.5x_8 + 5.0x_9 + 4.2x_{10}
$$

Where:
- **u_j** = users served per librarian-hour in slot j (efficiency coefficient)

---

## 1.3 Constraints (10 constraints)

### Constraint 1: Total Librarian-Hours Availability
$$
\sum_{j=1}^{10} x_j \leq 200
$$

Total allocated librarian-hours cannot exceed 200 hours per day.

---

### Constraint 2: Total Seats Capacity
$$
\sum_{j=1}^{10} s_j^{req} \cdot x_j \leq 300
$$

Expanded:
$$
1.6x_1 + 1.8x_2 + 2.0x_3 + 1.8x_4 + 1.2x_5 + 1.2x_6 + 1.6x_7 + 1.4x_8 + 1.4x_9 + 1.3x_{10} \leq 300
$$

Where **s_j^req** = seats required per librarian-hour in slot j.

---

### Constraint 3: Total Computers Capacity
$$
\sum_{j=1}^{10} c_j^{req} \cdot x_j \leq 40
$$

Expanded:
$$
0.2x_1 + 0.25x_2 + 0.3x_3 + 0.25x_4 + 0.15x_5 + 0.15x_6 + 0.2x_7 + 0.15x_8 + 0.15x_9 + 0.12x_{10} \leq 40
$$

Where **c_j^req** = computers required per librarian-hour in slot j.

---

### Constraint 4: Total Books Usage
$$
\sum_{j=1}^{10} b_j^{req} \cdot x_j \leq 1200
$$

Expanded:
$$
3x_1 + 4x_2 + 5x_3 + 4x_4 + 2x_5 + 2x_6 + 3x_7 + 2x_8 + 2x_9 + 1x_{10} \leq 1200
$$

Where **b_j^req** = books circulated per librarian-hour in slot j.

---

### Constraint 5: Minimum Morning Coverage
$$
x_1 + x_2 + x_3 \geq 40
$$

At least 40 librarian-hours must be allocated to morning slots (8am-11am).

---

### Constraint 6: Minimum Afternoon User Coverage
$$
\sum_{j=4}^{7} u_j \cdot x_j \geq 120
$$

Expanded:
$$
6.5x_4 + 4.0x_5 + 4.5x_6 + 6.0x_7 \geq 120
$$

At least 120 users must be served during afternoon slots (11am-3pm).

---

### Constraint 7: Minimum Quiet Zone Coverage
$$
x_8 + x_9 \geq 20
$$

At least 20 librarian-hours must be allocated to quiet study zones (3pm-5pm).

---

### Constraint 8: Budget Constraint
$$
\sum_{j=1}^{10} 10 \cdot x_j \leq 4000
$$

Total cost of librarian-hours cannot exceed budget of 4000 currency units.

---

### Constraint 9: Maximum Hours per Slot
$$
\begin{aligned}
x_1 &\leq 30 \\
x_2 &\leq 30 \\
x_3 &\leq 30 \\
x_4 &\leq 25 \\
x_5 &\leq 20 \\
x_6 &\leq 20 \\
x_7 &\leq 25 \\
x_8 &\leq 20 \\
x_9 &\leq 20 \\
x_{10} &\leq 20
\end{aligned}
$$

Physical capacity limits for each time slot.

---

### Constraint 10: Non-Negativity
$$
x_j \geq 0 \quad \forall j = 1, 2, ..., 10
$$

Librarian-hours cannot be negative.

---

## 1.4 Complete LP Model Summary

**Decision Variables:** 10 (x₁ through x₁₀)

**Constraints:** 10 binding constraints
1. Total librarian-hours
2. Total seats
3. Total computers
4. Total books
5. Minimum morning coverage
6. Minimum afternoon user coverage
7. Minimum quiet zone coverage
8. Budget constraint
9. Per-slot maximum (10 individual constraints, counted as 1 group)
10. Non-negativity

**Objective:** Maximize total users served

**Solution Method:** Simplex algorithm via PuLP (CBC solver)

---

# PROBLEM 2: Assignment Problem (Hungarian Method)

## 2.1 Problem Description

Assign **10 librarians** to **10 activities** such that:
- Each librarian is assigned to exactly one activity
- Each activity is assigned exactly one librarian
- Total assignment cost is minimized

---

## 2.2 Decision Variables (100 binary variables)

Let **a_ij** ∈ {0, 1} for i = 1, 2, ..., 10 and j = 1, 2, ..., 10

Where:
- **a_ij = 1** if librarian i is assigned to activity j
- **a_ij = 0** otherwise

This creates a 10×10 assignment matrix.

---

## 2.3 Objective Function

**Minimize total assignment cost:**

$$
\text{Minimize } C = \sum_{i=1}^{10} \sum_{j=1}^{10} c_{ij} \cdot a_{ij}
$$

Where **c_ij** = cost of assigning librarian i to activity j (from cost matrix)

---

## 2.4 Constraints

### Constraint 1: Each Librarian Assigned to One Activity
$$
\sum_{j=1}^{10} a_{ij} = 1 \quad \forall i = 1, 2, ..., 10
$$

Each librarian must be assigned to exactly one activity.

---

### Constraint 2: Each Activity Assigned One Librarian
$$
\sum_{i=1}^{10} a_{ij} = 1 \quad \forall j = 1, 2, ..., 10
$$

Each activity must have exactly one librarian assigned.

---

### Constraint 3: Binary Variables
$$
a_{ij} \in \{0, 1\} \quad \forall i, j
$$

Assignment variables are binary (0 or 1).

---

## 2.5 Activities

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

---

## 2.6 Solution Method

**Hungarian Algorithm** via `scipy.optimize.linear_sum_assignment`
- O(n³) complexity
- Guarantees optimal solution
- Finds minimum cost perfect matching

---

# PROBLEM 3: Transportation Problem

## 3.1 Problem Description

Distribute books from **10 supply centers** (regional warehouses) to **10 branch libraries** to:
- Satisfy all branch demands
- Respect supply limitations
- Minimize total shipping cost

---

## 3.2 Decision Variables (100 variables)

Let **y_ij** = number of book units shipped from supply center i to branch j

Where:
- i = 1, 2, ..., 10 (supply centers S1 through S10)
- j = 1, 2, ..., 10 (branches B1 through B10)

Total variables: 10 × 10 = 100

---

## 3.3 Objective Function

**Minimize total transportation cost:**

$$
\text{Minimize } T = \sum_{i=1}^{10} \sum_{j=1}^{10} tc_{ij} \cdot y_{ij}
$$

Where **tc_ij** = transportation cost per book unit from supply i to branch j

---

## 3.4 Constraints

### Supply Constraints (10 constraints)
$$
\sum_{j=1}^{10} y_{ij} \leq supply_i \quad \forall i = 1, 2, ..., 10
$$

Total shipments from each supply center cannot exceed its supply.

**Supply values:**
- S1: 150, S2: 120, S3: 130, S4: 140, S5: 110
- S6: 100, S7: 125, S8: 115, S9: 135, S10: 120
- **Total Supply = 1250**

---

### Demand Constraints (10 constraints)
$$
\sum_{i=1}^{10} y_{ij} \geq demand_j \quad \forall j = 1, 2, ..., 10
$$

Total shipments to each branch must satisfy its demand.

**Demand values:**
- B1: 90, B2: 110, B3: 120, B4: 100, B5: 130
- B6: 95, B7: 125, B8: 105, B9: 150, B10: 125
- **Total Demand = 1150**

---

### Non-Negativity (100 constraints)
$$
y_{ij} \geq 0 \quad \forall i, j
$$

Cannot ship negative quantities.

---

## 3.5 Balancing

Since **Total Supply (1250) > Total Demand (1150)**:
- Add a **dummy demand node** with demand = 100
- Assign zero cost to dummy shipments
- This balances the transportation problem

---

## 3.6 Solution Method

**Linear Programming** via PuLP
- Formulated as standard transportation LP
- Solved using Simplex method (CBC solver)
- Results in optimal shipment plan

---

# SENSITIVITY ANALYSIS

## Approach

Simple parametric sensitivity analysis:
1. **Baseline**: Solve with original parameters
2. **-10% Scenario**: Reduce total librarian-hours to 180
3. **+10% Scenario**: Increase total librarian-hours to 220
4. **Compare**: Analyze change in objective value and allocations

---

## Interpretation

The sensitivity test shows:
- **Impact of resource changes** on service capacity
- **Shadow price approximation** for librarian-hours constraint
- **Robustness** of the optimal solution
- **Marginal value** of additional resources

---

# ASSUMPTIONS

1. **Divisibility**: Librarian-hours can be fractionally allocated
2. **Independence**: Time slots operate independently
3. **Linearity**: User service scales linearly with librarian-hours
4. **Deterministic**: All parameters are known with certainty
5. **Single Period**: Daily optimization (not multi-day scheduling)
6. **Homogeneous Staff**: All librarians have similar base capabilities
7. **Fixed Costs**: Transportation costs are constant per unit
8. **Balanced Assignment**: Each librarian assigned to exactly one activity
9. **Simulated Data**: All data generated using realistic ranges (teacher-approved)
10. **No Preemption**: Once assigned, activities continue for the day

---

# CONCLUSION

This formulation provides a comprehensive optimization framework for library resource management, integrating:
- **Resource allocation** (LP with 10 variables, 10 constraints)
- **Staff assignment** (10×10 assignment problem)
- **Book distribution** (10×10 transportation problem)

All problems satisfy the project requirements and are solved using standard OR techniques implemented in Python.

---

**Document Version**: 1.0  
**Last Updated**: December 4, 2025  
**Project**: Operations Research - Library Optimization
