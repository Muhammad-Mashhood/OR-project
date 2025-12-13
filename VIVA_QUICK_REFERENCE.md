# 🎯 VIVA QUICK REFERENCE - 4 MEMBER DIVISION

---

## 👥 **TEAM ASSIGNMENTS**

### **Member 1: LINEAR PROGRAMMING** 📊
- **Code:** Lines 130-158 (solve_simplex), Lines 305-380 (Tab 1)
- **Variables:** x₁ to x₁₀ (10 decision variables = librarian-hours)
- **Objective:** **MAXIMIZE** Z = 5.0x₁ + 6.0x₂ + ... + 4.2x₁₀ (users served)
- **Constraints:** 10 constraints (resources, minimums, budget)
- **Optimal:** Z* ≈ 1,055 users/day, ~200 hours used

### **Member 2: ASSIGNMENT PROBLEM** 👥
- **Code:** Lines 160-167 (solve_assignment), Lines 382-441 (Tab 2)
- **Variables:** aᵢⱼ (100 binary variables, 10×10 matching)
- **Objective:** **MINIMIZE** Z = Σ Σ cᵢⱼ × aᵢⱼ (assignment cost)
- **Constraints:** 20 constraints (10 rows + 10 columns = 1 each)
- **Optimal:** Z* ≈ 42-48 units, one-to-one matching

### **Member 3: TRANSPORTATION PROBLEM** 🚚
- **Code:** Lines 169-206 (solve_transport), Lines 443-507 (Tab 3)
- **Variables:** yᵢⱼ (100 continuous variables = books shipped)
- **Objective:** **MINIMIZE** Z = Σ Σ tᵢⱼ × yᵢⱼ (shipping cost)
- **Supply/Demand:** 1,250 books supply, 1,150 demand, 100 surplus
- **Optimal:** Z* ≈ $3,200-3,400

### **Member 4: SENSITIVITY ANALYSIS** 🔬
- **Code:** Lines 509-647 (entire Tab 4)
- **What:** Test how Z* changes with ±20% parameter variation
- **Shadow Price:** λ ≈ 5.35 users per librarian-hour (critical!)
- **Integration:** Connects all 3 problems, identifies bottlenecks
- **Purpose:** What-if analysis, investment prioritization

---

## 📝 **PREPARATION CHECKLIST**

### **Each Member Must Know:**
- [ ] Your objective function (maximize/minimize what?)
- [ ] Decision variables (what are you deciding? units?)
- [ ] Number of variables (10 or 100?)
- [ ] All constraints (what limits you?)
- [ ] Optimal solution value (typical Z*)
- [ ] Solution method (Simplex, Hungarian, etc.)
- [ ] Your code section (line numbers)
- [ ] Real-world meaning (library context)

---

## 🎤 **TOP 10 VIVA QUESTIONS (ALL MEMBERS)**

### 1. "What is Operations Research?"
**Answer:** Application of mathematical models to optimize decisions. We use LP, Assignment, and Transportation for library resource management.

### 2. "What are you maximizing/minimizing?"
- **M1 (LP):** Maximizing total users served (Z ≈ 1,055)
- **M2 (Assignment):** Minimizing assignment cost (Z ≈ 42-48)
- **M3 (Transport):** Minimizing shipping cost (Z ≈ $3,200)
- **M4 (Sensitivity):** Testing how Z changes with parameters

### 3. "What do your variables represent?"
- **M1:** xⱼ = librarian working hours in slot j (person-hours)
- **M2:** aᵢⱼ = 1 if librarian i → activity j, else 0 (binary)
- **M3:** yᵢⱼ = books shipped from warehouse i → branch j (quantity)
- **M4:** Testing parameter values (hours, seats, computers, etc.)

### 4. "Explain one constraint in detail"
- **M1:** Pick any of 10 LP constraints (seats, computers, budget...)
- **M2:** Row constraint: Σⱼ aᵢⱼ = 1 (each librarian one activity)
- **M3:** Supply: Σⱼ yᵢⱼ ≤ supply_i (can't ship more than have)
- **M4:** Shadow price validity range constraint

### 5. "What solving method did you use?"
- **M1:** Simplex Method (via PuLP/CBC solver)
- **M2:** Hungarian Algorithm (O(n³), SciPy implementation)
- **M3:** Simplex (special LP network structure)
- **M4:** Parametric testing (re-solve for each test value)

### 6. "What is the optimal solution?"
- **M1:** ~1,055 users/day with ~200 librarian-hours
- **M2:** Total cost ~42-48 (10 optimal assignments)
- **M3:** Total shipping cost ~$3,200-3,400 for 1,150 books
- **M4:** Shadow price ~5.35 users per additional hour

### 7. "What does 'cost' mean in your problem?"
- **M1:** No cost—we maximize benefit (users served)
- **M2:** Suitability mismatch score (3=good, 8=poor, NOT money!)
- **M3:** Shipping cost per book in dollars ($2-6/book)
- **M4:** Testing cost of resource constraints

### 8. "Why this algorithm/method?"
- **M1:** Simplex is standard for LP, proven optimal, efficient
- **M2:** Hungarian is O(n³) vs 10! brute force (3,000× faster)
- **M3:** Network simplex exploits bipartite structure
- **M4:** Parametric analysis reveals marginal values

### 9. "How does your code work?"
- **M1:** Build PuLP model, add objective + constraints, solve
- **M2:** Use scipy.optimize.linear_sum_assignment(cost_matrix)
- **M3:** Balance supply/demand, build PuLP transport model
- **M4:** Loop: modify parameter → re-solve → record Z → plot

### 10. "What is the real-world application?"
- **M1:** Staff scheduling to maximize daily library users
- **M2:** Task assignment based on librarian skills
- **M3:** Book distribution logistics optimization
- **M4:** Investment decisions (hire staff vs buy equipment)

---

## 💡 **MEMBER-SPECIFIC KEY FACTS**

### **Member 1 (LP) - Remember:**
- 10 variables: x₁ to x₁₀ (time slots 8am-6pm)
- Objective coefficients: 5.0, 6.0, 7.0, 6.5, 4.0, 4.5, 6.0, 5.5, 5.0, 4.2 (users/hour)
- Best slot: S3 (10-11am) with u₃ = 7.0
- Worst slot: S10 (5-6pm) with u₁₀ = 4.2
- Total capacity: 200 librarian-hours

### **Member 2 (Assignment) - Remember:**
- 100 binary variables: aᵢⱼ ∈ {0,1}
- Cost range: 2 to 9 (skill mismatch, lower better)
- NOT money—it's suitability score!
- 10 activities: Issue Desk, Returns, Digital Lab, Children's, Silent Hall, Cataloguing, Research, Event Mgmt, Reference, Outreach
- Hungarian = O(n³) = ~1,000 ops vs 10! = 3,628,800

### **Member 3 (Transportation) - Remember:**
- 100 continuous variables: yᵢⱼ ≥ 0 (books)
- Supply: 1,250 books from 10 warehouses
- Demand: 1,150 books to 10 branches
- Surplus: 100 books (stored via dummy node at cost 0)
- Cost matrix: $2-6 per book (geography-based)
- Special LP with 0/1 coefficients

### **Member 4 (Sensitivity) - Remember:**
- Shadow price λ ≈ 5.35 users per additional hour
- Test range: ±20% (80% to 120% of base)
- Binding constraint: LHS = RHS, λ > 0 (bottleneck)
- Non-binding: LHS < RHS, λ = 0 (surplus)
- Ranking: Librarian-hours (critical) > Seats > Books > Budget > Computers
- Integration: LP + Assignment + Transport = complete system

---

## 🔥 **DIFFICULT QUESTIONS (BE PREPARED!)**

### "Why 10 variables? Why not 8 or 12?"
**Answer:** Project requirements specified 10 variables minimum. We chose 10 time slots (8am-6pm hourly) as it matches realistic library operating hours and gives granular control.

### "How did you get the cost matrix values?"
**Answer:** Simulated based on skill-activity compatibility. Real data is proprietary. We assigned lower costs (3-4) for good matches (e.g., experienced librarian for Research Support) and higher costs (7-9) for poor matches (e.g., junior staff for Event Management).

### "What if supply < demand?"
**Answer:** Add dummy supply node with zero cost. All dummy shipments represent unmet demand (shortage). In our case, supply > demand, so we use dummy demand (surplus storage).

### "Is your solution globally optimal?"
- **LP:** Yes, Simplex guarantees global optimum for convex LP
- **Assignment:** Yes, Hungarian guarantees global optimum
- **Transport:** Yes, special LP with proven global optimum
- **All three are mathematically guaranteed optimal, not heuristic!**

### "What are the limitations?"
1. **Static:** Single-day optimization, no multi-period planning
2. **Deterministic:** Fixed demand, no uncertainty modeling
3. **Linear:** Assumes linear scalability (may not be realistic)
4. **Simplified costs:** Assignment/transport costs are estimates
5. **No preferences:** Assignment ignores individual preferences

---

## 🎯 **PRESENTATION FLOW (Recommended)**

### **Opening (All Together - 30 sec):**
"We've built a Public Library Resource Allocation System using three OR techniques—Linear Programming for staff scheduling, Assignment for task matching, and Transportation for book distribution logistics, integrated with sensitivity analysis."

### **Then Each Member (2-3 min each):**

**M1:** "I'll explain the Linear Programming problem where we maximize users served by allocating 200 librarian-hours across 10 time slots, subject to constraints on seats, computers, books, and budget. Our optimal solution serves 1,055 users daily."

**M2:** "I'll cover the Assignment problem where we minimize mismatch cost by matching 10 librarians to 10 activities one-to-one using the Hungarian Algorithm, achieving total cost around 42 units."

**M3:** "I'll discuss the Transportation problem where we minimize shipping costs by distributing 1,250 books from 10 warehouses to 10 branches, handling a 100-book surplus via dummy demand."

**M4:** "I'll present Sensitivity Analysis which tests how objective values change with parameter variations. We found librarian-hours has shadow price 5.35, making it the critical bottleneck, guiding investment priorities."

---

## 📚 **STUDY STRATEGY**

### **2 Days Before:**
- Each member reads their section (LP, Assignment, Transport, Sensitivity)
- Practice explaining objective + variables + constraints to a friend
- Run the app and match numbers to equations

### **1 Day Before:**
- Full team mock viva (45 minutes)
- Each member presents (5 min) + takes questions (5 min)
- Practice writing key equations on whiteboard
- Review difficult questions together

### **Morning of Viva:**
- Quick review of this reference card
- Each member reviews their optimal Z* value
- Practice "handoff" between members
- Stay calm—you know this!

---

## ✅ **FINAL CONFIDENCE CHECK**

Before viva, each member should confidently answer:

1. ✅ What am I maximizing/minimizing?
2. ✅ What do my variables represent?
3. ✅ What is my optimal solution value?
4. ✅ Which solving method did I use?
5. ✅ Why is this problem important?

**If yes to all 5 → You're ready! 🚀**

---

**Good luck team! You've got this! 💪**

**Remember:** 
- Speak clearly and confidently
- Use the whiteboard for equations
- Give real-world examples
- If stuck, relate back to library management
- Support your teammates during their questions
