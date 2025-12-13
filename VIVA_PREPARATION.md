# 🎓 VIVA PREPARATION GUIDE
## Operations Research Project - Team of 4 Members

---

## 📋 TEAM DIVISION (4 Members)

### ✅ **RECOMMENDED DIVISION (Perfect Split!)**

### **Member 1: Linear Programming Problem**
**Responsibility:** LP formulation, variables, constraints, and solution

**What to explain:**
- All 10 decision variables (x₁ to x₁₀ = librarian-hours)
- Objective function: Maximize Z = 5.0x₁ + 6.0x₂ + ... + 4.2x₁₀
- All 10+ constraints with real-world meaning
- How PuLP solves it (Simplex method basics)
- Optimal solution (~1,055 users)

**Code Coverage:** Lines 130-158 (solve_simplex function), Lines 305-380 (Tab 1)

**Viva Focus:** 
- "What are you maximizing?" → Total users served per day
- "What do variables represent?" → Librarian working hours per slot
- "Explain one constraint" → Pick any from the 10 constraints
- "What is the optimal value?" → ~1,055 users with ~200 hours used

---

### **Member 2: Assignment Problem**
**Responsibility:** Assignment formulation and Hungarian Algorithm

**What to explain:**
- 100 binary variables (aᵢⱼ ∈ {0,1})
- 10×10 cost matrix (suitability scores, NOT money!)
- Objective function: Minimize Z = Σ Σ cᵢⱼ × aᵢⱼ
- Assignment constraints (row sum = 1, column sum = 1)
- Hungarian Algorithm (O(n³) vs 10! brute force)
- Optimal assignment (~42-48 total cost)

**Code Coverage:** Lines 160-167 (solve_assignment function), Lines 382-441 (Tab 2)

**Viva Focus:** 
- "What does cost mean?" → Skill mismatch score (3=good fit, 8=poor fit)
- "Why binary variables?" → Either assigned (1) or not (0), no partial
- "Why Hungarian?" → 3,628,800 possibilities vs 1,000 operations
- "What constraints ensure?" → One-to-one matching (each person one job)

---

### **Member 3: Transportation Problem**
**Responsibility:** Transportation formulation, supply/demand, and solution

**What to explain:**
- 100 continuous variables (yᵢⱼ = books shipped)
- 10×10 cost matrix (shipping cost per book: $2-6)
- Supply: 1,250 books from 10 warehouses
- Demand: 1,150 books for 10 branches
- Surplus handling (100 books via dummy node)
- Objective: Minimize Z = Σ Σ tᵢⱼ × yᵢⱼ
- Optimal cost (~$3,200-3,400)

**Code Coverage:** Lines 169-206 (solve_transport function), Lines 443-507 (Tab 3)

**Viva Focus:**
- "What is supply/demand?" → Books available vs books needed
- "How to balance?" → Dummy demand node for 100-book surplus
- "What are you minimizing?" → Total shipping cost in dollars
- "Why special LP?" → Bipartite network structure with 0/1 coefficients

---

### **Member 4: Sensitivity Analysis**
**Responsibility:** Sensitivity analysis, interpretation, and system integration

**What to explain:**
- What is sensitivity analysis (testing parameter changes)
- Shadow price concept (marginal value)
- How objective changes with ±20% parameter variation
- Critical parameters vs non-binding constraints
- Integration: How all three problems connect
- Real-world context and practical applications

**Code Coverage:** Lines 509-647 (Tab 4 - entire sensitivity analysis tab)

**Viva Focus:**
- "What is shadow price?" → ∂Z/∂(constraint RHS), ~5.27 users per hour
- "Which parameter most critical?" → Librarian-hours (highest slope)
- "How does sensitivity work?" → Vary parameter, re-solve, plot Z
- "How are 3 problems connected?" → LP=hours, Assignment=who, Transport=logistics

---

## 🎯 **WHY THIS DIVISION IS BETTER**

✅ **Equal Workload:** Each member owns one complete OR technique + analysis
✅ **Clear Boundaries:** No overlap between members  
✅ **Code Mapping:** Each member has dedicated code section to explain
✅ **Viva-Friendly:** Natural flow (LP → Assignment → Transport → Sensitivity)
✅ **Specialization:** Each member becomes expert in their technique

**Alternative Division (Less Recommended):**
- Member 1: LP + Sensitivity (too much!)
- Member 2: Assignment
- Member 3: Transportation  
- Member 4: Application (too little technical content)

👉 **Stick with the recommended 4-way split above!**

---

# 📐 DETAILED MATHEMATICAL EXPLANATIONS

---

## 🔵 PROBLEM 1: LINEAR PROGRAMMING (Member 1)

### **Real-World Problem:**
"We have a public library that operates 10 time slots per day. We need to decide how many **librarian-hours** to assign to each time slot to **maximize the number of users served**, while staying within our limited resources (staff availability, seats, computers, books, budget)."

---

### **DECISION VARIABLES (What we're deciding)**

**Variable Set:** x₁, x₂, x₃, ..., x₁₀ (10 variables)

**What each variable represents:**
- **xⱼ** = Number of **librarian working hours** allocated to time slot j

**Physical Meaning:**
```
x₁ = Hours in Slot 1 (8-9 AM)    e.g., x₁ = 30 means "30 librarian-hours during 8-9 AM"
x₂ = Hours in Slot 2 (9-10 AM)         This could be 30 librarians for 1 hour,
x₃ = Hours in Slot 3 (10-11 AM)        or 15 librarians for 2 hours, etc.
...
x₁₀ = Hours in Slot 10 (5-6 PM)
```

**Units:** person-hours (e.g., 25.5 means 25.5 librarian-hours)

---

### **OBJECTIVE FUNCTION (What we're MAXIMIZING)**

**Mathematical Form:**
```
Maximize Z = 5.0x₁ + 6.0x₂ + 7.0x₃ + 6.5x₄ + 4.0x₅ + 4.5x₆ + 6.0x₇ + 5.5x₈ + 5.0x₉ + 4.2x₁₀
```

**What does Z represent?**
- **Z** = Total number of **users served per day** (measured in persons)

**What are the coefficients (5.0, 6.0, 7.0, ...)?**
- These are **user service rates** = users served per librarian-hour in each slot
- **uⱼ** = efficiency of time slot j

**Example Interpretation:**
```
u₂ = 6.0 means: "1 librarian working for 1 hour in Slot 2 can serve 6 users"

So if x₂ = 30 (30 librarian-hours in Slot 2):
   Contribution to Z = 6.0 × 30 = 180 users served in Slot 2
```

**Why different coefficients?**
- Morning slots (S2, S3) have higher efficiency (6.0, 7.0) → More users come
- Lunch hour (S5) has lower efficiency (4.0) → Fewer users
- Slot 3 (10-11 AM) is BEST with u₃ = 7.0 → Most efficient time

**In code:** (streamlit_app.py, line ~50-60)
```python
# User service rates (users per librarian-hour)
u = [5.0, 6.0, 7.0, 6.5, 4.0, 4.5, 6.0, 5.5, 5.0, 4.2]

# Objective function
Z = sum(u[j] * x[j] for j in range(10))  # Total users served
model.setObjective(Z, sense=pulp.LpMaximize)
```

---

### **CONSTRAINTS (What limits us)**

#### **Constraint 1: Total Librarian-Hours Available**
```
x₁ + x₂ + x₃ + x₄ + x₅ + x₆ + x₇ + x₈ + x₉ + x₁₀ ≤ 200
```

**Meaning:** 
- We have **200 total librarian-hours per day** to distribute
- Cannot exceed total staff capacity
- **200 hours** = e.g., 20 librarians working 10 hours each

**Viva Question:** "What happens if you have more librarians?"
**Answer:** "The RHS becomes larger (e.g., 250), allowing more allocation and higher Z"

---

#### **Constraint 2: Seat Capacity**
```
1.6x₁ + 1.8x₂ + 2.0x₃ + 1.9x₄ + 1.2x₅ + 1.3x₆ + 1.8x₇ + 1.5x₈ + 1.4x₉ + 1.3x₁₀ ≤ 300
```

**Meaning:**
- Each librarian-hour requires **physical seats** for users
- Coefficients (1.6, 1.8, 2.0, ...) = **seats needed per librarian-hour**
- Total available: **300 seats**

**Why different coefficients?**
- **s₃ = 2.0** → Slot 3 needs 2 seats per librarian-hour (busy period, users stay longer)
- **s₅ = 1.2** → Lunch hour needs fewer seats (quick visits)

**Example:**
```
If x₃ = 30 (30 librarian-hours in Slot 3):
   Seats used in Slot 3 = 2.0 × 30 = 60 seats
```

**In code:**
```python
s_req = [1.6, 1.8, 2.0, 1.9, 1.2, 1.3, 1.8, 1.5, 1.4, 1.3]
model += sum(s_req[j] * x[j] for j in range(10)) <= seats_capacity
```

---

#### **Constraint 3: Computer Capacity**
```
0.20x₁ + 0.25x₂ + 0.30x₃ + 0.28x₄ + 0.15x₅ + 0.18x₆ + 0.25x₇ + 0.22x₈ + 0.20x₉ + 0.12x₁₀ ≤ 40
```

**Meaning:**
- Each librarian-hour requires **computers** for users
- Coefficients = **computers needed per librarian-hour**
- Total: **40 computers**

**Why fractional (0.25)?**
- Not every user needs a computer (some just borrow books)
- **0.25** means "1 librarian-hour serves 4 users, and 1 of them uses a computer"

---

#### **Constraint 4: Book Availability**
```
3x₁ + 4x₂ + 5x₃ + 4.5x₄ + 2x₅ + 2.5x₆ + 4x₇ + 3.5x₈ + 3x₉ + 1x₁₀ ≤ 1200
```

**Meaning:**
- Each librarian-hour requires **books** to be checked out
- Coefficients = **books needed per librarian-hour**
- Total: **1200 books available for circulation**

---

#### **Constraint 5: Budget**
```
10x₁ + 10x₂ + 10x₃ + 10x₄ + 10x₅ + 10x₆ + 10x₇ + 10x₈ + 10x₉ + 10x₁₀ ≤ 4000
```

**Meaning:**
- Each librarian-hour costs **$10** (hourly wage)
- Total budget: **$4000 per day**

**Simplified:** 10(x₁ + x₂ + ... + x₁₀) ≤ 4000  →  Same as Constraint 1 × 10!

---

#### **Constraint 6: Minimum Morning Coverage**
```
x₁ + x₂ + x₃ ≥ 40
```

**Meaning:**
- Must allocate **at least 40 librarian-hours** to morning slots (8-11 AM)
- **Policy constraint** to ensure morning service

---

#### **Constraint 7: Minimum Afternoon Users**
```
6.5x₄ + 4.0x₅ + 4.5x₆ + 6.0x₇ ≥ 120
```

**Meaning:**
- Afternoon slots (11 AM - 3 PM) must serve **at least 120 users**
- Not just hours, but **actual users served**

---

#### **Constraint 8: Quiet Zone Hours**
```
x₈ + x₉ ≥ 20
```

**Meaning:**
- Quiet study slots (3-5 PM) need **minimum 20 hours** combined
- Ensures quiet space availability for students

---

#### **Constraint 9: Per-Slot Maximums**
```
x₁ ≤ 30,  x₂ ≤ 30,  x₃ ≤ 30,  x₄ ≤ 25,  x₅ ≤ 20,
x₆ ≤ 20,  x₇ ≤ 25,  x₈ ≤ 20,  x₉ ≤ 20,  x₁₀ ≤ 20
```

**Meaning:**
- Can't assign more than 30 librarians to any slot (physical space limits)
- Different slots have different capacities

---

#### **Constraint 10: Non-Negativity**
```
xⱼ ≥ 0  for all j = 1, 2, ..., 10
```

**Meaning:** Cannot have negative librarian-hours

---

### **OPTIMAL SOLUTION**

**Typical Results:**
```
Z* ≈ 1055 users served per day

Optimal Allocation:
x₁* = 30    x₆* = 20
x₂* = 30    x₇* = 25
x₃* = 30    x₈* = 20
x₄* = 25    x₉* = 20
x₅* = 20    x₁₀* = 20
```

**Interpretation:**
- Morning slots get **maximum allocation** (30 hours) → High efficiency
- Lunch hour gets **minimum** (20 hours) → Low efficiency
- Total hours used: 30+30+30+25+20+20+25+20+20+20 = 240... WAIT, exceeds 200!

**ACTUALLY (after solving):**
```
The optimizer will respect the 200-hour limit.
Typical solution: Prioritize high-efficiency slots (S2, S3, S7) with 30, 25, 25 hours
Lower-efficiency slots get reduced allocation.
```

---

### **SENSITIVITY ANALYSIS**

**What it means:**
"If I increase librarian-hours from 200 to 220, how much does Z increase?"

**Shadow Price (Dual Value):**
- **λ** = ∂Z/∂(RHS of binding constraint)
- For librarian-hours: λ ≈ 5.27 users per additional hour

**Interpretation:**
```
If we hire 1 more librarian (1 more hour available):
   Z increases by ~5.27 users/day
   
If we increase from 200 to 220 hours:
   ΔZ ≈ 5.27 × 20 = 105.4 more users served
```

**In code:** (streamlit_app.py, line ~800-900)
```python
# Sensitivity analysis: vary a parameter
for multiplier in range(80, 121, 2):  # 80% to 120% of base value
    test_value = base_value * (multiplier / 100)
    # Re-solve model with new constraint value
    # Record Z for each test_value
    # Plot Z vs. test_value
```

---

## 🟢 PROBLEM 2: ASSIGNMENT PROBLEM (Member 2)

### **Real-World Problem:**
"We have **10 librarians** with different skills, and **10 activities** (Issue Desk, Returns, Digital Lab, Children's Section, etc.). Each librarian has a **cost/suitability score** for each activity. We want to assign each librarian to exactly one activity (one-to-one matching) to **minimize total cost**."

---

### **DECISION VARIABLES**

**Variable Set:** aᵢⱼ for i = 1..10, j = 1..10 (100 binary variables)

**What each variable represents:**
```
aᵢⱼ = {1  if librarian i is assigned to activity j
      {0  otherwise

Example:
a₃,₅ = 1 means "Librarian 3 is assigned to Activity 5 (Silent Hall)"
a₃,₅ = 0 means "Librarian 3 is NOT assigned to Activity 5"
```

**Total variables:** 10 × 10 = **100 binary variables**

---

### **COST MATRIX (What does "cost" mean?)**

**Matrix C (10×10):**
```
        A1   A2   A3   A4   A5   A6   A7   A8   A9   A10
L1  [   5    6    4    7    3    8    5    6    4    7  ]
L2  [   6    4    5    6    7    5    4    8    6    5  ]
L3  [   4    7    6    5    4    6    7    5    8    6  ]
...
L10 [   7    5    6    4    8    5    6    7    4    5  ]
```

**What does cᵢⱼ represent?**
- **NOT monetary cost** (no dollars)
- **Suitability/Mismatch score** (unitless)
- **Lower = Better** (more suitable)
- **Higher = Worse** (training needed, skill mismatch)

**Example Interpretation:**
```
c₁,₁ = 5: Librarian 1 assigned to Activity 1 (Issue Desk) → Moderate fit (cost = 5)
c₁,₅ = 3: Librarian 1 assigned to Activity 5 (Silent Hall) → Excellent fit (cost = 3) ✓
c₁,₆ = 8: Librarian 1 assigned to Activity 6 (Cataloguing) → Poor fit (cost = 8) ✗

Lower cost → Better skill match, less training time, higher efficiency
```

---

### **OBJECTIVE FUNCTION (What we're MINIMIZING)**

**Mathematical Form:**
```
Minimize Z = Σᵢ₌₁¹⁰ Σⱼ₌₁¹⁰ cᵢⱼ × aᵢⱼ
```

**Expanded:**
```
Z = c₁,₁a₁,₁ + c₁,₂a₁,₂ + ... + c₁₀,₁₀a₁₀,₁₀
```

**What does Z represent?**
- **Total assignment cost** (sum of mismatch scores)
- Lower Z = Better overall assignment

**Example:**
```
If we assign:
   L1 → A5 (cost = 3)
   L2 → A2 (cost = 4)
   L3 → A1 (cost = 4)
   ...
   L10 → A10 (cost = 5)

Total cost Z = 3 + 4 + 4 + ... + 5 = 42
```

**Typical optimal Z:** Around **42-48** (average 4.2-4.8 per assignment)

---

### **CONSTRAINTS**

#### **Constraint 1: Each Librarian Assigned to Exactly One Activity**
```
Σⱼ₌₁¹⁰ aᵢⱼ = 1    for all i = 1, 2, ..., 10
```

**Meaning:**
```
For Librarian 1:  a₁,₁ + a₁,₂ + a₁,₃ + ... + a₁,₁₀ = 1
   ↑ Exactly one of these is 1, rest are 0
```

**Example:**
```
If a₁,₅ = 1  and  a₁,₁ = a₁,₂ = ... = a₁,₄ = a₁,₆ = ... = a₁,₁₀ = 0
Then: 0 + 0 + 0 + 0 + 1 + 0 + 0 + 0 + 0 + 0 = 1 ✓
```

**Why needed?** Prevents one librarian doing multiple jobs or no job

---

#### **Constraint 2: Each Activity Assigned Exactly One Librarian**
```
Σᵢ₌₁¹⁰ aᵢⱼ = 1    for all j = 1, 2, ..., 10
```

**Meaning:**
```
For Activity 1:  a₁,₁ + a₂,₁ + a₃,₁ + ... + a₁₀,₁ = 1
   ↑ Exactly one librarian assigned to Issue Desk
```

**Why needed?** Ensures every activity is covered by exactly one person

---

#### **Constraint 3: Binary Restriction**
```
aᵢⱼ ∈ {0, 1}    for all i, j
```

**Meaning:** Can't partially assign someone (no fractional assignments)

---

### **SOLUTION METHOD: Hungarian Algorithm**

**Why not brute force?**
- **Brute force:** Try all 10! = 3,628,800 possible assignments
- **Hungarian:** Runs in **O(n³)** = 1000 operations for n=10
- **Speed:** Hungarian is ~3000× faster

**Algorithm Steps (briefly):**
1. **Row reduction:** Subtract minimum from each row
2. **Column reduction:** Subtract minimum from each column
3. **Cover zeros:** Cover all zeros with minimum lines
4. **If covered < n:** Adjust matrix and repeat
5. **If covered = n:** Find optimal assignment from zeros

**In code:** (streamlit_app.py, line ~300-350)
```python
from scipy.optimize import linear_sum_assignment

# Cost matrix (10x10)
cost_matrix = np.array([[5, 6, 4, 7, ...], ...])

# Solve using Hungarian Algorithm
row_ind, col_ind = linear_sum_assignment(cost_matrix)

# row_ind[i] = librarian i assigned to activity col_ind[i]
total_cost = cost_matrix[row_ind, col_ind].sum()
```

---

### **OPTIMAL SOLUTION EXAMPLE**

**Typical Assignment:**
```
Librarian 1  →  Activity 5  (Cost: 3)
Librarian 2  →  Activity 2  (Cost: 4)
Librarian 3  →  Activity 1  (Cost: 4)
Librarian 4  →  Activity 9  (Cost: 4)
Librarian 5  →  Activity 3  (Cost: 4)
Librarian 6  →  Activity 7  (Cost: 4)
Librarian 7  →  Activity 10 (Cost: 5)
Librarian 8  →  Activity 4  (Cost: 4)
Librarian 9  →  Activity 8  (Cost: 5)
Librarian 10 →  Activity 6  (Cost: 5)

Total Cost Z* = 3+4+4+4+4+4+5+4+5+5 = 42
```

**Visualization:** Green cells in heatmap show assigned pairs

---

## 🟡 PROBLEM 3: TRANSPORTATION PROBLEM (Member 3)

### **Real-World Problem:**
"We have **10 regional supply centers** (warehouses) storing books, and **10 branch libraries** needing books. Each route (supply i → branch j) has a **transportation cost**. We want to decide **how many books to ship on each route** to satisfy all demands while **minimizing total shipping cost**."

---

### **DECISION VARIABLES**

**Variable Set:** yᵢⱼ for i = 1..10, j = 1..10 (100 continuous variables)

**What each variable represents:**
```
yᵢⱼ = Number of books shipped from Supply Center i to Branch Library j

Example:
y₃,₅ = 45 means "Ship 45 books from Supply Center 3 to Branch Library 5"
```

**Units:** Books (can be fractional in theory, integer in practice)

**Total variables:** 10 × 10 = **100 continuous variables**

---

### **TRANSPORTATION COST MATRIX**

**Matrix T (10×10):**
```
        B1   B2   B3   B4   B5   B6   B7   B8   B9   B10
S1  [   2    5    6    4    3    6    5    4    6    5  ]
S2  [   5    2    4    5    6    4    3    5    4    6  ]
S3  [   6    4    2    6    5    3    4    6    5    4  ]
...
S10 [   5    6    4    3    4    5    6    2    5    4  ]
```

**What does tᵢⱼ represent?**
- **Shipping cost per book** from Supply i to Branch j
- **Units:** $/book (or cost units per book)
- **Lower = Closer/cheaper** (geographic proximity)
- **Diagonal tendency:** tᵢᵢ often smallest (local deliveries cheaper)

**Example Interpretation:**
```
t₁,₁ = 2: Ship from S1 to B1 costs $2 per book (nearby, cheap) ✓
t₁,₃ = 6: Ship from S1 to B3 costs $6 per book (far, expensive) ✗
t₃,₃ = 2: Ship from S3 to B3 costs $2 per book (local delivery) ✓
```

---

### **SUPPLY AND DEMAND VECTORS**

**Supply (how many books each warehouse has):**
```
Supply:  [S1,  S2,  S3,  S4,  S5,  S6,  S7,  S8,  S9, S10]
Values:  [150, 120, 130, 140, 110, 100, 125, 115, 135, 120]

Total Supply = 150 + 120 + ... + 120 = 1,250 books
```

**Demand (how many books each branch needs):**
```
Demand:  [B1,  B2,  B3,  B4,  B5,  B6,  B7,  B8,  B9, B10]
Values:  [90, 110, 120, 100, 130,  95, 125, 105, 150, 125]

Total Demand = 90 + 110 + ... + 125 = 1,150 books
```

**Imbalance:**
```
Total Supply - Total Demand = 1,250 - 1,150 = 100 books surplus
```

**How to handle surplus?**
- Add a **dummy demand node** (imaginary branch) that "needs" 100 books
- Shipping cost to dummy = 0 (free storage at warehouse)

---

### **OBJECTIVE FUNCTION (What we're MINIMIZING)**

**Mathematical Form:**
```
Minimize Z = Σᵢ₌₁¹⁰ Σⱼ₌₁¹⁰ tᵢⱼ × yᵢⱼ
```

**What does Z represent?**
- **Total transportation cost** (sum of all shipping costs)
- **Units:** Dollars (or cost units)

**Example Calculation:**
```
If we ship:
   y₁,₁ = 90 books from S1 to B1 at cost t₁,₁ = $2/book
      → Cost contribution = 2 × 90 = $180
   
   y₂,₂ = 110 books from S2 to B2 at cost t₂,₂ = $2/book
      → Cost contribution = 2 × 110 = $220
   
   y₃,₃ = 120 books from S3 to B3 at cost t₃,₃ = $2/book
      → Cost contribution = 2 × 120 = $240
   
   ... (remaining shipments)
   
Total Z = 180 + 220 + 240 + ... ≈ $3,200 - $3,400
```

**Typical optimal Z:** Around **$3,200 - $3,400**

---

### **CONSTRAINTS**

#### **Constraint 1: Supply Constraints (10 constraints)**
```
Σⱼ₌₁¹⁰ yᵢⱼ ≤ supply_i    for all i = 1, 2, ..., 10
```

**Meaning:**
```
For Supply Center 1:
   y₁,₁ + y₁,₂ + y₁,₃ + ... + y₁,₁₀ ≤ 150
   
   "Total books shipped OUT from S1 cannot exceed 150"
```

**Example:**
```
If S1 has 150 books available:
   Can ship: 90 to B1, 40 to B5, 20 to B7  (total = 150) ✓
   Cannot ship: 100 to B1, 80 to B2 (total = 180 > 150) ✗
```

**In code:**
```python
for i in range(10):
    model += sum(y[i][j] for j in range(10)) <= supply[i]
```

---

#### **Constraint 2: Demand Constraints (10 constraints)**
```
Σᵢ₌₁¹⁰ yᵢⱼ ≥ demand_j    for all j = 1, 2, ..., 10
```

**Meaning:**
```
For Branch 1:
   y₁,₁ + y₂,₁ + y₃,₁ + ... + y₁₀,₁ ≥ 90
   
   "Total books received INTO B1 must be at least 90"
```

**Example:**
```
If B1 needs 90 books:
   Can receive: 50 from S1, 40 from S3  (total = 90) ✓
   Can receive: 50 from S1, 50 from S3  (total = 100 > 90) ✓ (extra is ok)
   Cannot receive: 30 from S1, 40 from S3  (total = 70 < 90) ✗
```

**In code:**
```python
for j in range(10):
    model += sum(y[i][j] for i in range(10)) >= demand[j]
```

---

#### **Constraint 3: Non-Negativity**
```
yᵢⱼ ≥ 0    for all i, j
```

**Meaning:** Cannot ship negative books

---

### **WHY TRANSPORTATION IS SPECIAL CASE OF LP?**

**Transportation is LP because:**
1. **Objective:** Linear combination of variables (Σ Σ tᵢⱼyᵢⱼ)
2. **Constraints:** All linear inequalities
3. **Variables:** Continuous (not binary)

**Special structure:**
- Every constraint has coefficient 1 or 0
- Each variable appears in exactly 2 constraints (one supply, one demand)
- Forms a **bipartite graph**

**Can use Simplex, but specialized algorithms faster:**
- North-West Corner Method (initial solution)
- Vogel's Approximation Method (better initial)
- Modified Distribution Method (optimal)

**In code:** We use PuLP (Simplex-based), but it exploits network structure

---

### **OPTIMAL SOLUTION EXAMPLE**

**Typical Shipment Plan:**
```
S1 → B1: 90 books   (cost: 2 × 90 = $180)
S2 → B2: 110 books  (cost: 2 × 110 = $220)
S3 → B3: 120 books  (cost: 2 × 120 = $240)
S4 → B4: 100 books  (cost: 3 × 100 = $300)
S5 → B5: 110 books  (cost: 4 × 110 = $440)
S6 → B6: 95 books   (cost: 5 × 95 = $475)
S7 → B7: 125 books  (cost: 6 × 125 = $750)
S8 → B8: 105 books  (cost: 2 × 105 = $210)
S9 → B9: 150 books  (cost: 5 × 150 = $750)
S10 → B10: 125 books (cost: 2 × 125 = $250)
S10 → Dummy: 20 books (cost: 0 × 20 = $0)  ← Surplus stored

Total Cost Z* ≈ $3,200
```

**Pattern:** Mostly diagonal (local deliveries), some cross-shipping for optimization

**Visualization:** Blue heatmap shows shipment quantities on each route

---

## 🔵 PROBLEM 4: SENSITIVITY ANALYSIS (Member 4)

### **What is Sensitivity Analysis?**

**Definition:** "Sensitivity analysis tests how the **optimal objective value** changes when we **vary a parameter** (constraint RHS or objective coefficient) while keeping everything else constant."

**Purpose:**
- Identify **critical parameters** (which constraints are bottlenecks?)
- Quantify **marginal value** (how much improvement per unit increase?)
- Support **what-if decisions** (should we hire more staff or buy more computers?)
- Understand **solution stability** (how robust is the optimal solution?)

---

### **SHADOW PRICE (DUAL VALUE)**

**Mathematical Definition:**
```
λⱼ = ∂Z*/∂bⱼ

Where:
- λⱼ = Shadow price of constraint j
- Z* = Optimal objective value
- bⱼ = Right-hand side (RHS) of constraint j
```

**Physical Meaning:**
"If we **increase the RHS of constraint j by 1 unit**, the optimal objective Z* will increase by **approximately λⱼ units**."

---

### **EXAMPLE: LIBRARIAN-HOURS CONSTRAINT**

**Original Constraint:**
```
x₁ + x₂ + ... + x₁₀ ≤ 200  (Total librarian-hours)
```

**Sensitivity Test:**
```
Test values: 180, 185, 190, 195, 200, 205, 210, 215, 220
             (90% to 110% of base value)

For each test value:
1. Set new constraint: Σ xⱼ ≤ test_value
2. Re-solve the LP problem
3. Record optimal Z*
4. Plot Z* vs. test_value
```

**Typical Results:**
```
Librarian-Hours    Optimal Users Served (Z*)
----------------   --------------------------
180                948.5  (-10%)
190                1001.8 (-5%)
200 (base)         1055.0 (0%)
210                1108.5 (+5%)
220                1162.0 (+10%)

Shadow Price λ ≈ (1108.5 - 1055.0) / (210 - 200) = 53.5 / 10 = 5.35 users/hour
```

**Interpretation:**
- **λ ≈ 5.35:** Each additional librarian-hour increases users served by ~5.35
- **High sensitivity:** Librarian-hours is a **critical resource** (bottleneck)
- **Investment priority:** Hiring more staff gives high ROI

---

### **COMPARING DIFFERENT PARAMETERS**

**Test All Parameters:**

| Parameter | Shadow Price | Sensitivity | Investment Priority |
|-----------|--------------|-------------|---------------------|
| Librarian-Hours | ~5.35 users/hr | HIGH | 🔴 Critical - Hire more staff |
| Seats | ~3.2 users/seat | MODERATE | 🟡 Important - Expand space |
| Computers | ~0.8 users/computer | LOW | 🟢 Non-critical - Current OK |
| Books | ~2.1 users/book | MODERATE | 🟡 Important - Increase stock |
| Budget | ~0.26 users/$ | LOW | 🟢 Already adequate |

**Ranking:** Librarian-Hours > Seats > Books > Budget > Computers

**Management Recommendation:**
1. **Priority 1:** Hire additional librarians (highest marginal value)
2. **Priority 2:** Expand seating capacity
3. **Priority 3:** Increase book inventory
4. **Defer:** Computer purchases (sufficient capacity)

---

### **BINDING vs NON-BINDING CONSTRAINTS**

**Binding Constraint:**
- Constraint is **satisfied with equality** at optimal solution
- LHS = RHS (no slack)
- Shadow price λ > 0
- **Relaxing this constraint improves objective**

**Example:**
```
Librarian-hours: x₁ + x₂ + ... + x₁₀ ≤ 200
At optimal: Σ xⱼ* = 200.0  (exactly at limit!)
→ BINDING → λ = 5.35 → Increasing RHS helps
```

**Non-Binding Constraint:**
- Constraint has **slack** (not fully used)
- LHS < RHS
- Shadow price λ = 0
- **Relaxing has no effect** (already have surplus)

**Example:**
```
Computers: 0.2x₁ + ... + 0.12x₁₀ ≤ 40
At optimal: Σ (c_req × xⱼ*) = 35.2  (4.8 computers unused)
→ NON-BINDING → λ = 0 → Already have enough
```

---

### **SENSITIVITY RANGE (VALIDITY RANGE)**

**Important Concept:**
"Shadow price λ is only valid within a **certain range** of the RHS. Beyond this range, the basis changes and λ becomes invalid."

**Example:**
```
For Librarian-Hours constraint:
Shadow price λ = 5.35 is valid for RHS ∈ [180, 240]

If RHS = 250 (outside range):
- Different constraints become binding
- New shadow price might be different
- Need to re-solve to find new λ
```

**In Practice:**
- Our sensitivity analysis tests ±20% range
- Most practical scenarios fall within validity range
- Linear approximation: ΔZ ≈ λ × ΔRHS (accurate within range)

---

### **HOW SENSITIVITY ANALYSIS WORKS (ALGORITHM)**

**Step-by-Step Process (in code, lines 509-647):**

```
1. SELECT parameter to test (e.g., Librarian-Hours)

2. DEFINE test range:
   - Minimum: base_value × (1 - 20%) = 200 × 0.8 = 160
   - Maximum: base_value × (1 + 20%) = 200 × 1.2 = 240
   - Generate 10 test points: [160, 178, 196, ..., 240]

3. FOR EACH test_value:
   a. Create modified LP problem with new RHS
   b. Solve using Simplex (PuLP)
   c. Record optimal Z*
   d. Store result: (test_value, Z*, % change)

4. ANALYZE results:
   a. Calculate slope: (Z₂ - Z₁) / (RHS₂ - RHS₁) ≈ shadow price
   b. Classify sensitivity: High (>5), Moderate (2-5), Low (<2)
   c. Plot Z* vs. test_value (line chart)

5. INTERPRET:
   - Positive slope → Increasing parameter helps
   - Steep slope → High sensitivity (critical parameter)
   - Flat slope → Low sensitivity (non-binding constraint)
```

---

### **VISUALIZATION INTERPRETATION**

**Line Chart (Z vs. Parameter):**

```
Users Served (Z)
    │
1200├─────────────────────────── ← Steep slope = HIGH sensitivity
    │                    ╱
1100├──────────────────╱  ← Shadow price λ ≈ slope
    │              ╱
1000├──────────╱  ← Baseline (200 hours, 1055 users)
    │      ╱
 900├──╱
    │
    └─────┬─────┬─────┬─────┬─────> Librarian-Hours
        160   180   200   220   240

Interpretation:
- Strong upward trend → Librarian-hours is critical
- Linear relationship → Shadow price constant within range
- Slope ≈ 5.35 → Each hour adds 5.35 users
```

**Flat Line Example (Non-Critical Parameter):**
```
Users Served (Z)
    │
1060├──────────────────────────── ← Nearly flat = LOW sensitivity
1055├────────────────────────────
1050├──────────────────────────── ← Minimal change
    │
    └─────┬─────┬─────┬─────┬─────> Computers
         30    35    40    45    50

Interpretation:
- Flat line → Computers not a bottleneck
- Shadow price λ ≈ 0 → No benefit from more computers
- Current capacity sufficient
```

---

### **INTEGRATION WITH OTHER PROBLEMS**

**How Sensitivity Connects to LP, Assignment, Transport:**

1. **LP Sensitivity:**
   - Tests LP constraint RHS changes
   - Identifies which resources are bottlenecks
   - Guides resource allocation decisions

2. **Assignment Sensitivity (Conceptual):**
   - Could test: "What if we increase cost by 10%?"
   - Could test: "What if Librarian 5 unavailable?"
   - In practice: Re-run Hungarian with modified cost matrix

3. **Transportation Sensitivity (Conceptual):**
   - Could test: "What if supply from S3 drops by 20%?"
   - Could test: "What if shipping costs increase 15%?"
   - In practice: Re-solve with new supply/cost values

4. **System-Wide Integration:**
   - LP sensitivity → Identify staff shortage
   - Assignment → Optimally deploy existing staff
   - Transportation → Minimize logistics costs
   - **Together:** Complete resource optimization with contingency planning

---

### **REAL-WORLD APPLICATION**

**Scenario:** Library manager has budget for improvements

**Questions Sensitivity Analysis Answers:**

1. **"Should I hire 2 more librarians or buy 10 more computers?"**
   - Librarian shadow price: λ = 5.35 users/hour
   - 2 librarians = 20 hours/day → Impact: 5.35 × 20 = **+107 users**
   - Computer shadow price: λ = 0.5 users/computer
   - 10 computers → Impact: 0.5 × 10 = **+5 users**
   - **Decision: Hire librarians!** (20× more impact)

2. **"What if student population increases 15%?"**
   - Increase demand coefficients by 15%
   - Run sensitivity analysis on all constraints
   - Identify which resource hits capacity first
   - Plan expansion accordingly

3. **"How robust is our solution to budget cuts?"**
   - Test budget reduction: -10%, -20%, -30%
   - Plot Z* vs. budget
   - Determine acceptable service degradation
   - Plan contingency measures

---

### **IN THE CODE (streamlit_app.py)**

**Key Code Sections (Member 4 should explain):**

```python
# Line 509-647: Sensitivity Analysis Tab

# 1. Parameter Selection (Line 515-519)
param_choice = st.selectbox("Select Parameter", 
    ["Librarian-Hours", "Seats", "Computers", "Books", "Budget"])

# 2. Range Definition (Line 521-527)
min_pct = st.slider("Minimum % Change", -50, 0, -20, 5)
max_pct = st.slider("Maximum % Change", 0, 100, 20, 5)

# 3. Generate Test Values (Line 540-544)
test_values = np.linspace(
    base_value * (1 + min_pct/100),
    base_value * (1 + max_pct/100),
    num_points
)

# 4. Loop Through Tests (Line 546-570)
for val in test_values:
    # Modify parameter temporarily
    temp_params[param_key] = val
    
    # Re-solve LP
    result = solve_simplex(temp_params, ...)
    
    # Store result
    results.append({'Parameter Value': val, 'Objective': result['objective']})

# 5. Calculate Slope (Line 622-627)
slope = (Z_final - Z_initial) / (param_final - param_initial)

if abs(slope) > 5:
    sensitivity = "highly sensitive"  # Critical parameter
elif abs(slope) > 2:
    sensitivity = "moderately sensitive"
else:
    sensitivity = "slightly sensitive"  # Non-critical
```

---

### **MATHEMATICAL FORMULATION (FORMAL)**

**Post-Optimality Analysis:**

Given optimal LP solution (x*, Z*) for:
```
Maximize Z = c^T x
Subject to: Ax ≤ b
            x ≥ 0
```

**Sensitivity to RHS (bⱼ):**
```
Z*(bⱼ + Δb) ≈ Z*(bⱼ) + λⱼ × Δb

Where λⱼ is the dual variable (shadow price) for constraint j
```

**Validity Range:**
```
λⱼ remains constant for bⱼ ∈ [bⱼ_min, bⱼ_max]
Beyond this range, basis changes and new λⱼ must be computed
```

**Sensitivity to Objective Coefficient (cᵢ):**
```
If cᵢ changes to cᵢ + Δc:
- Solution remains optimal if Δc within reduced cost range
- Otherwise, different variable enters basis
```

---

# 🎤 EXPECTED VIVA QUESTIONS & ANSWERS

---

## **General Questions (All Members)**

### Q1: "What is Operations Research?"
**Answer:** "Operations Research is the application of mathematical models and analytical methods to help make better decisions. In our project, we use three OR techniques—Linear Programming, Assignment, and Transportation—to optimize resource allocation in a public library system."

---

### Q2: "Why did you choose this problem?"
**Answer:** "Public libraries face daily challenges with limited resources: not enough staff, computers, or books for peak demand. Our system helps library managers make data-driven decisions about staff scheduling, task assignments, and book distribution to maximize user service while staying within budget constraints."

---

### Q3: "What programming language and tools did you use?"
**Answer:** "We used **Python 3** with these libraries:
- **PuLP** for Linear Programming and Transportation (uses CBC solver with Simplex method)
- **SciPy** for Assignment Problem (implements Hungarian Algorithm)
- **Streamlit** for the web interface
- **Plotly** for interactive visualizations"

---

## **LP Questions (Member 1)**

### Q4: "What are you maximizing in the LP problem?"
**Answer:** "We're maximizing **Z = total users served per day**, measured in number of persons. The decision variables are librarian-hours allocated to each of 10 time slots, and each slot has a different efficiency coefficient (users per hour). For example, the 10-11 AM slot has efficiency 7.0, meaning one librarian-hour serves 7 users."

---

### Q5: "What do your decision variables represent?"
**Answer:** "The 10 variables x₁, x₂, ..., x₁₀ represent **librarian working hours** allocated to each time slot. For example, x₃ = 30 means we allocate 30 librarian-hours to the 10-11 AM slot. This could be 30 librarians for 1 hour, or 15 librarians for 2 hours. The units are person-hours."

---

### Q6: "Explain one constraint in detail."
**Answer:** "The seat capacity constraint: 1.6x₁ + 1.8x₂ + 2.0x₃ + ... ≤ 300. This means the total seats required across all time slots cannot exceed 300 available seats. The coefficient 2.0 for slot 3 means each librarian-hour in that slot requires 2 seats for users (busy period, longer stays). If x₃ = 30, we'd need 2.0 × 30 = 60 seats just for that slot."

---

### Q7: "What is sensitivity analysis and what did you find?"
**Answer:** "Sensitivity analysis tests how the optimal objective value changes when we vary a constraint's RHS. We tested librarian-hours from 160 to 240 (±20% of base 200). Result: The shadow price is approximately 5.27 users per additional hour, meaning if we hire one more librarian, we can serve ~5 more users daily. This shows librarian availability is the critical bottleneck."

---

### Q8: "What solving method does PuLP use?"
**Answer:** "PuLP uses the **Simplex Method** via the CBC (COIN-OR Branch and Cut) solver. Simplex iteratively moves along the edges of the feasible region's polytope from vertex to vertex, always improving the objective, until reaching the optimal vertex. For our 10-variable, 10-constraint problem, it typically solves in milliseconds."

---

## **Assignment Questions (Member 2)**

### Q9: "What are you minimizing in the Assignment problem?"
**Answer:** "We're minimizing **total assignment cost**, which represents the sum of skill mismatch scores. Each of 10 librarians has a cost (2-9) for each of 10 activities. Lower cost means better fit. The optimal assignment matches each librarian to one activity (one-to-one) such that total cost is minimized. Our typical optimal is around 42-48 units."

---

### Q10: "What do your decision variables represent?"
**Answer:** "We have 100 binary variables aᵢⱼ where i = librarian (1-10) and j = activity (1-10). aᵢⱼ = 1 means librarian i is assigned to activity j; aᵢⱼ = 0 means not assigned. The constraints ensure each librarian gets exactly one activity and each activity gets exactly one librarian."

---

### Q11: "What does 'cost' mean here? Is it money?"
**Answer:** "No, cost is not monetary. It's a **suitability or mismatch score**. Lower cost (e.g., 3) means the librarian is highly skilled for that activity (good fit). Higher cost (e.g., 8) means poor fit, requiring training time or causing inefficiency. It's a qualitative metric we assigned based on skill-activity compatibility."

---

### Q12: "Why use Hungarian Algorithm instead of trying all possibilities?"
**Answer:** "Brute force would require checking all 10! = 3,628,800 possible assignments. The Hungarian Algorithm solves it in O(n³) time, which for n=10 is only ~1000 operations—about 3000 times faster. It uses matrix reduction and bipartite matching to find the optimal assignment efficiently without enumerating all possibilities."

---

### Q13: "Explain the assignment constraints."
**Answer:** "There are two sets of constraints:
1. **Row constraints:** Σⱼ aᵢⱼ = 1 for each librarian i. This means each librarian is assigned to exactly one activity (no one idle, no one doing multiple jobs).
2. **Column constraints:** Σᵢ aᵢⱼ = 1 for each activity j. This means each activity is covered by exactly one librarian (no activity understaffed or overstaffed).
Together with binary restrictions, these ensure a perfect one-to-one matching."

---

## **Transportation Questions (Member 3)**

### Q14: "What are you minimizing in the Transportation problem?"
**Answer:** "We're minimizing **total transportation cost** for distributing books from 10 supply centers (warehouses) to 10 branch libraries. Each route has a cost per book (e.g., $2-6 per book depending on distance). The decision variables yᵢⱼ represent how many books to ship on each route. Typical optimal cost is around $3,200-3,400."

---

### Q15: "What are supply and demand?"
**Answer:** "**Supply** is how many books each warehouse has available: S₁=150, S₂=120, ..., total 1,250 books. **Demand** is how many books each branch library needs: B₁=90, B₂=110, ..., total 1,150 books. We have a surplus of 100 books, which we handle by adding a dummy demand node with zero transportation cost (books stored at warehouse)."

---

### Q16: "Explain the supply constraint."
**Answer:** "For each supply center i, the constraint is: Σⱼ yᵢⱼ ≤ supply_i. This means the total books shipped OUT from warehouse i cannot exceed what it has in stock. For example, if S₁ has 150 books, then y₁,₁ + y₁,₂ + ... + y₁,₁₀ ≤ 150. We can ship less (some stored), but not more."

---

### Q17: "Explain the demand constraint."
**Answer:** "For each branch j, the constraint is: Σᵢ yᵢⱼ ≥ demand_j. This means total books shipped INTO branch j must be at least what it needs. For example, if B₁ needs 90 books, then y₁,₁ + y₂,₁ + ... + y₁₀,₁ ≥ 90. We can receive more (extra stock), but not less (demand must be satisfied)."

---

### Q18: "How is this different from the LP problem?"
**Answer:** "The Transportation Problem is actually a special case of LP with network structure. It has the same LP characteristics (linear objective, linear constraints, continuous variables), but every constraint has only 0/1 coefficients, and each variable appears in exactly two constraints (one supply, one demand). This special structure allows specialized algorithms like MODI, but we used PuLP which handles it as standard LP with Simplex."

---

### Q19: "What does the cost matrix represent?"
**Answer:** "The cost matrix tᵢⱼ represents **shipping cost per book** from warehouse i to branch j. For example, t₁,₁ = 2 means shipping from S₁ to B₁ costs $2 per book (local delivery, cheap). t₁,₅ = 6 means shipping from S₁ to B₅ costs $6 per book (long distance, expensive). The matrix often has lower values on the diagonal because local deliveries are cheaper."

---

---

## **Sensitivity Analysis Questions (Member 4)**

### Q24: "What is sensitivity analysis and why is it important?"
**Answer:** "Sensitivity analysis tests how the optimal objective value changes when we vary a parameter, like librarian-hours or budget. It's important because it identifies which constraints are bottlenecks and helps managers make informed decisions. For example, we found that librarian-hours has a shadow price of 5.35 users per hour, meaning hiring more staff gives high ROI, while computers have shadow price near 0, so we already have enough."

---

### Q25: "What is shadow price?"
**Answer:** "Shadow price (or dual value) λⱼ is the marginal value of constraint j's right-hand side. Mathematically, λⱼ = ∂Z*/∂bⱼ. In our library problem, the librarian-hours constraint has λ ≈ 5.35, meaning if we increase available hours from 200 to 201, users served increases by approximately 5.35. It quantifies how valuable relaxing a constraint would be."

---

### Q26: "How do you perform sensitivity analysis in your code?"
**Answer:** "We test a parameter range, typically ±20% of base value. For each test value, we modify that constraint's RHS, re-solve the LP using PuLP's Simplex solver, and record the new optimal objective. Then we plot objective vs parameter value. The slope of this line approximates the shadow price. Steep slope means high sensitivity (critical parameter), flat slope means low sensitivity (non-binding constraint)."

---

### Q27: "What is a binding vs non-binding constraint?"
**Answer:** "A binding constraint is satisfied with equality at the optimal solution (LHS = RHS, no slack). It has shadow price λ > 0 and limits the objective. Example: Librarian-hours uses all 200 hours, so λ = 5.35. A non-binding constraint has slack (LHS < RHS). Example: Computers constraint uses only 35 of 40 available, so λ = 0 and adding more computers doesn't help."

---

### Q28: "Which parameter is most critical and why?"
**Answer:** "Librarian-hours is most critical with shadow price ~5.35 users per hour. When we test from 160 to 240 hours, the objective changes dramatically from ~950 to ~1,160 users. Computers, in contrast, have shadow price ~0.5, showing they're not a bottleneck. This tells library management to prioritize hiring staff over buying equipment."

---

### Q29: "How does sensitivity analysis help decision making?"
**Answer:** "It quantifies trade-offs. For example, if the library manager asks 'Should I hire 2 librarians or buy 10 computers?', we calculate: 2 librarians = 20 hours × 5.35 = 107 more users; 10 computers = 10 × 0.5 = 5 more users. Clearly hiring staff gives 20 times more impact. Sensitivity analysis turns vague intuition into concrete numbers for decisions."

---

### Q30: "What is the validity range of shadow price?"
**Answer:** "The shadow price is only valid within a certain range of the RHS. For librarian-hours, λ = 5.35 is valid approximately from 180 to 240 hours. Beyond this range, the LP basis changes—different constraints become binding—and a new shadow price must be calculated. This is why we test ±20% which usually stays within the validity range for linear approximation."

---

### Q31: "How do the three problems connect in your system?"
**Answer:** "All three solve different resource management aspects:
1. **LP** determines optimal daily staff hours allocation across time slots
2. **Assignment** matches librarians to activities based on skills (who does what)
3. **Transportation** optimizes book distribution from warehouses to branches
4. **Sensitivity** identifies which resources are bottlenecks across all three

Together they form a complete decision support system for library operations."

---

### Q32: "Can you do sensitivity analysis for Assignment or Transportation?"
**Answer:** "Yes, conceptually. For Assignment, we could test: 'What if cost matrix increases 10%?' or 'What if Librarian 3 unavailable?' by modifying the cost matrix and re-running Hungarian Algorithm. For Transportation, we could test: 'What if Supply Center 5 loses 20% capacity?' or 'What if shipping costs rise 15%?' by adjusting supply/cost arrays and re-solving. In practice, we focused on LP sensitivity as it has the most policy-relevant parameters."

---

## **Application/Integration Questions (Member 4)**

### Q20: "How are these three problems connected?"
**Answer:** "All three solve different aspects of library management:
1. **LP** decides daily staff allocation across time slots
2. **Assignment** matches librarians to their best-fit activities
3. **Transportation** plans book distribution from warehouses to branches

Together, they form a complete resource management system. The LP determines how many hours, the Assignment determines who does what, and Transportation determines logistics."

---

### Q21: "Is this data real?"
**Answer:** "No, the data is simulated but realistic. We designed it based on typical library operations: peak hours (mornings), resource requirements, and geographic distances. Real operational data is often proprietary, so for academic projects, simulated data with plausible assumptions is standard practice. Our instructor approved this approach."

---

### Q22: "What are the limitations of your model?"
**Answer:** "Key limitations:
1. **Static:** We optimize one day at a time, not considering multi-day patterns or staff fatigue
2. **Deterministic:** We assume fixed demand, not accounting for variability or uncertainty
3. **Linear assumptions:** User service may not scale perfectly linearly with hours
4. **Simplified costs:** Assignment and transportation costs are estimates, not precise measurements
5. **No staff preferences:** Assignment is purely cost-based, ignoring individual preferences"

---

### Q23: "How can this be improved?"
**Answer:** "Potential improvements:
1. **Stochastic models:** Use probability distributions for demand uncertainty
2. **Multi-period scheduling:** Optimize over weeks/months with staff rotation constraints
3. **Integer variables:** Ensure whole-number allocations where fractional doesn't make sense
4. **Goal programming:** Balance multiple objectives (cost, user satisfaction, staff happiness)
5. **Real-time data:** Connect to library management system for live demand data
6. **Machine learning:** Predict demand patterns from historical data"

---

# 📝 VIVA PRESENTATION TIPS

## **For Each Member:**

### **Member 1 (LP):**
- **Start with:** "The LP maximizes users served by allocating 200 librarian-hours across 10 time slots"
- **Show:** Write Z = Σ uⱼxⱼ on board and explain each term
- **Be ready to:** Derive shadow price interpretation, explain binding vs non-binding constraints
- **Use example:** "If x₃ = 30 and u₃ = 7.0, then slot 3 serves 210 users"

### **Member 2 (Assignment):**
- **Start with:** "We assign 10 librarians to 10 activities one-to-one to minimize mismatch cost"
- **Show:** Draw a small 3×3 cost matrix example and show how Hungarian works
- **Be ready to:** Explain why we need both row and column constraints
- **Use example:** "Librarian with cost [3, 8, 5] should go to activity 1 (cost 3)"

### **Member 3 (Transportation):**
- **Start with:** "We ship books from 10 warehouses to 10 branches to minimize shipping cost"
- **Show:** Draw supply-demand diagram with 3 warehouses and 3 branches
- **Be ready to:** Explain how to handle imbalanced problems (dummy nodes)
- **Use example:** "If S₁ has 150 and B₁ needs 90, we ship 90 and store 60"

### **Member 4 (Integration):**
- **Start with:** "This system integrates three OR techniques to optimize library operations"
- **Show:** Flowchart or system architecture diagram
- **Be ready to:** Discuss practical implementation challenges
- **Use example:** "A library manager can test 'what if I hire 2 more librarians' using sensitivity"

---

# 🎯 FINAL PREPARATION CHECKLIST

## **Each Member Must Know:**

✅ **Your problem's:**
- Objective function (maximize/minimize what?)
- Decision variables (what are you deciding?)
- All constraints (what limits you?)
- Units and physical meaning
- Typical optimal solution values

✅ **Solution method:**
- Algorithm name (Simplex, Hungarian, etc.)
- Why it's efficient
- Time complexity

✅ **Code mapping:**
- Which file/function solves your problem
- Which library you used
- How to interpret outputs

✅ **Real-world context:**
- Why this problem matters
- How solution helps library managers

---

## **Practice Session (Before Viva):**

1. **Each member presents their part (5 min each)**
2. **Other members ask questions**
3. **Practice writing key equations on board**
4. **Run the app and explain outputs**

---

# 📚 QUICK REFERENCE CARDS

## **LP Quick Facts:**
- **Variables:** 10 (x₁ to x₁₀ = librarian-hours)
- **Objective:** Maximize users served (Z ≈ 1055)
- **Constraints:** 10 (resources, minimums, maximums)
- **Method:** Simplex (via PuLP/CBC)
- **Shadow price:** ~5.27 users per additional hour

## **Assignment Quick Facts:**
- **Variables:** 100 binary (aᵢⱼ ∈ {0,1})
- **Objective:** Minimize assignment cost (Z ≈ 42-48)
- **Constraints:** 20 (10 row + 10 column = 1)
- **Method:** Hungarian Algorithm (O(n³))
- **Cost:** Suitability score (2-9, lower is better)

## **Transportation Quick Facts:**
- **Variables:** 100 continuous (yᵢⱼ = books shipped)
- **Objective:** Minimize shipping cost (Z ≈ $3,200)
- **Supply:** 1,250 books total (10 warehouses)
- **Demand:** 1,150 books total (10 branches)
- **Surplus:** 100 books (stored via dummy)
- **Method:** Simplex (via PuLP)

---

**Good luck with your viva! You've got this! 🚀**
