# 🎯 Complete User Guide & Screenshot Instructions
## Public Library Resource Allocation System - Streamlit Version

---

## 📦 INSTALLATION & SETUP

### Step 1: Install All Dependencies

```powershell
cd "d:\OR project"
pip install -r requirements.txt
```

**What gets installed:**
- `streamlit` - Web application framework
- `pulp` - Linear programming solver
- `scipy` - Scientific computing (Hungarian algorithm)
- `numpy` - Numerical arrays
- `plotly` - Interactive visualizations
- `pandas` - Data manipulation

**Installation time:** 2-3 minutes

---

## 🚀 HOW TO RUN THE APPLICATION

### Method 1: Command Line (Recommended)

```powershell
cd "d:\OR project\src"
streamlit run streamlit_app.py
```

### Method 2: Direct from anywhere

```powershell
streamlit run "d:\OR project\src\streamlit_app.py"
```

**What happens:**
1. Streamlit server starts
2. Your default browser opens automatically
3. Application loads at `http://localhost:8501`
4. If browser doesn't open, manually navigate to the URL shown in terminal

---

## 🎨 APPLICATION FEATURES OVERVIEW

### Main Interface Components

1. **Header Section** (Top)
   - Project title with gradient background
   - Subtitle showing three optimization types

2. **Sidebar** (Left) - Parameter Controls
   - **LP Params Tab**: Adjust resource constraints
   - **Assignment Tab**: Edit cost matrix
   - **Transport Tab**: Modify supplies and demands

3. **Main Content** (Center) - 4 Tabs
   - **🎯 Linear Programming**: Solve LP and view allocation
   - **👥 Assignment Problem**: Solve and visualize assignments
   - **🚚 Transportation Problem**: Solve and see distribution
   - **📊 Sensitivity Analysis**: Test parameter variations

---

## 📖 DETAILED USAGE INSTRUCTIONS

### 🔧 PART 1: LINEAR PROGRAMMING TAB

#### How to Use:
1. **Adjust Parameters (Sidebar → LP Params tab)**
   - Use number inputs to change:
     - Total Librarian-Hours (50-500)
     - Total Seats (100-1000)
     - Total Computers (10-100)
     - Total Books (500-5000)
     - Budget (1000-10000)
   - Use sliders for policy constraints:
     - Min Morning Hours
     - Min Afternoon Users
     - Min Quiet Zone Hours

2. **Click "🚀 Solve LP Problem"**
   - Wait 1-2 seconds for solution
   - Status appears: "✅ Optimal Solution Found!"

3. **View Results:**
   - **Three metrics cards** show:
     - Total Users Served (maximized objective)
     - Total Hours Used (% of capacity)
     - Status (Optimal/Infeasible)
   
   - **Results Table** displays:
     - Time slot names
     - Allocated hours per slot
     - Users served per slot
     - Efficiency (users per hour)
   
   - **Bar Chart** visualizes allocation across 10 time slots

#### What You Can Change:
- **Increase Budget** → May allow more hours → More users served
- **Decrease Seats** → Creates tighter constraint → Fewer users
- **Change Min Morning Hours** → Forces reallocation

#### Expected Results (Default Parameters):
- Objective: ~1050-1100 users
- High allocation to morning slots (8-11am)
- Moderate allocation to afternoon (11am-3pm)
- Minimum allocation to quiet zones

---

### 👥 PART 2: ASSIGNMENT PROBLEM TAB

#### How to Use:
1. **View/Edit Cost Matrix (Sidebar → Assignment tab)**
   - Check "Show Cost Editor" box
   - Interactive spreadsheet appears
   - Edit any cell (librarian-activity cost)
   - Click "Apply Assignment Changes"

2. **Click "🚀 Solve Assignment Problem"**
   - Hungarian algorithm runs instantly
   - Status: "✅ Optimal Assignment Found!"

3. **View Results:**
   - **Metrics**: Total cost (minimized) and completion status
   
   - **Assignment Table** shows:
     - Librarian ID (L1-L10)
     - Activity ID (A1-A10)
     - Activity name (Issue Desk, Returns, etc.)
     - Individual cost
   
   - **Assignment Matrix Heatmap**:
     - Green cells = assignments made
     - Gray cells = not assigned
     - Hover to see costs

#### What You Can Change:
- **Edit cost matrix**: Change any librarian-activity cost
- **Lower costs** for preferred pairings
- **Higher costs** to discourage certain assignments

#### Expected Results (Default Data):
- Total cost: ~42-48
- Each librarian matched to one activity
- Lowest-cost assignments chosen (e.g., L1→A5, cost=2)

---

### 🚚 PART 3: TRANSPORTATION PROBLEM TAB

#### How to Use:
1. **View Current Supply/Demand**
   - Two metrics at top show totals
   - Green if balanced, orange if imbalanced

2. **Modify Supplies/Demands (Sidebar → Transport tab)**
   - **Supplies section**: 10 number inputs for S1-S10
   - **Demands section**: 10 number inputs for B1-B10
   - Change any values
   - Application auto-balances using dummy node

3. **Click "🚀 Solve Transportation Problem"**
   - LP solver runs (1-2 seconds)
   - Status: "✅ Optimal Distribution Plan Found!"

4. **View Results:**
   - **Metric**: Total transportation cost (minimized)
   
   - **Shipment Plan Table**:
     - From (supply center)
     - To (branch)
     - Quantity (books shipped)
     - Unit cost
     - Total cost per route
   - Only non-zero shipments shown
   
   - **Distribution Heatmap**:
     - Blue intensity = shipment quantity
     - Darker = more books
     - Hover for exact quantities

#### What You Can Change:
- **Increase supply at S1** → More books from S1
- **Increase demand at B5** → Forces more shipments to B5
- **Create imbalance** → Dummy node absorbs excess

#### Expected Results (Default Data):
- Total cost: ~3200-3400
- Most shipments to nearby branches (lower costs)
- Diagonal patterns (Sn → Bn) common
- Some supplies ship to multiple branches

---

### 📊 PART 4: SENSITIVITY ANALYSIS TAB

#### How to Use:
1. **Select Parameter to Analyze**
   - Dropdown menu with 5 options:
     - Librarian-Hours
     - Seats
     - Computers
     - Books
     - Budget

2. **Set Analysis Range**
   - **Min % Change slider**: -50% to 0% (default: -20%)
   - **Max % Change slider**: 0% to +100% (default: +20%)
   - **Number of test points**: 5-20 (default: 10)

3. **Click "🔬 Run Sensitivity Analysis"**
   - Solver runs multiple times (3-5 seconds)
   - Progress indicator shows

4. **View Results:**
   - **Three metrics**:
     - Base objective (current solution)
     - Best objective (highest found)
     - Worst objective (lowest found)
   
   - **Data Table**:
     - Parameter values tested
     - Resulting objective values
     - % change from baseline
   
   - **Line Chart**:
     - X-axis: % change in parameter
     - Y-axis: Objective value (users served)
     - Red dashed line: Baseline (0% change)
     - Hover for exact values
   
   - **Interpretation Box**:
     - Sensitivity level (high/moderate/slight)
     - Slope calculation (marginal value)
     - Relationship description

#### Example Analyses:

**A) Librarian-Hours Sensitivity (-20% to +20%)**
- **Result**: Highly sensitive
- **Interpretation**: Each 1% increase → ~5.5 more users
- **Conclusion**: Hiring more librarians has high ROI

**B) Computers Sensitivity (-20% to +20%)**
- **Result**: Slightly sensitive
- **Interpretation**: Small changes in objective
- **Conclusion**: Not a binding constraint

**C) Budget Sensitivity (-30% to +30%)**
- **Result**: Moderately sensitive
- **Interpretation**: Linear relationship
- **Conclusion**: Budget increases help until ~$4500

#### What You Can Learn:
- Which resources are **bottlenecks** (high sensitivity)
- Which resources are **abundant** (low sensitivity)
- **Marginal value** of each resource
- **Optimal investment strategy** (focus on sensitive parameters)

---

## 📸 SCREENSHOT GUIDE FOR REPORT

### Required Screenshots (Take These!)

#### Screenshot 1: Main Page + LP Solution ⭐ CRITICAL
**What to capture:**
- Full browser window
- Header with title
- Sidebar showing parameters
- LP tab selected
- Metrics showing objective
- Results table visible
- Bar chart visible

**How to get it:**
1. Run app
2. Go to LP tab
3. Click "Solve LP Problem"
4. Wait for results to load
5. Press `Windows + Shift + S`
6. Capture full window

**Use in report:** Section 5.1 (LP Results)

---

#### Screenshot 2: LP Bar Chart (Close-up) ⭐ CRITICAL
**What to capture:**
- Just the bar chart
- All 10 time slots visible
- Values on bars

**How to get it:**
1. Scroll to bar chart
2. Hover over it
3. Press `Windows + Shift + S`
4. Capture chart area

**Use in report:** Section 5.1 (Visual Analysis)

---

#### Screenshot 3: Assignment Results ⭐ CRITICAL
**What to capture:**
- Assignment tab selected
- Total cost metric
- Assignment table
- Assignment heatmap

**How to get it:**
1. Click Assignment tab
2. Click "Solve Assignment Problem"
3. Scroll to see both table and heatmap
4. Capture full tab content

**Use in report:** Section 5.3 (Assignment Results)

---

#### Screenshot 4: Assignment Matrix Heatmap (Close-up)
**What to capture:**
- Just the green assignment matrix
- Clear L1-L10 and A1-A10 labels

**How to get it:**
1. Scroll to heatmap
2. Capture just the visualization

**Use in report:** Section 5.3 (Visual Analysis)

---

#### Screenshot 5: Transportation Results ⭐ CRITICAL
**What to capture:**
- Transportation tab selected
- Total cost metric
- Shipment table (at least first 10 rows)
- Distribution heatmap

**How to get it:**
1. Click Transportation tab
2. Click "Solve Transportation Problem"
3. Capture full results

**Use in report:** Section 5.4 (Transportation Results)

---

#### Screenshot 6: Transportation Heatmap (Close-up)
**What to capture:**
- Just the blue heatmap
- S1-S10 and B1-B10 labels visible
- Color scale visible

**Use in report:** Section 5.4 (Visual Analysis)

---

#### Screenshot 7: Sensitivity Analysis Setup ⭐ CRITICAL
**What to capture:**
- Sensitivity tab selected
- Parameter dropdown showing selection
- Sliders with settings
- Before clicking "Run Analysis"

**How to get it:**
1. Click Sensitivity tab
2. Select "Librarian-Hours"
3. Set -20% to +20%, 10 points
4. Capture (before running)

**Use in report:** Section 5.2 (Methodology)

---

#### Screenshot 8: Sensitivity Analysis Results ⭐ CRITICAL
**What to capture:**
- All three metrics
- Data table
- Line chart with baseline
- Interpretation box

**How to get it:**
1. After setup, click "Run Sensitivity Analysis"
2. Wait for completion
3. Scroll to see all components
4. May need 2 screenshots (table + chart)

**Use in report:** Section 5.2 (Sensitivity Results)

---

#### Screenshot 9: Parameter Controls (Sidebar)
**What to capture:**
- Sidebar fully visible
- LP Params tab showing all inputs
- Resource constraints visible

**How to get it:**
1. Click sidebar
2. Ensure LP Params tab selected
3. Capture sidebar panel

**Use in report:** Section 4 (Data and Assumptions)

---

#### Screenshot 10: Custom Parameter Test (Optional, Bonus)
**What to capture:**
- Change a parameter (e.g., Budget to 5000)
- Show new results
- Compare with baseline

**How to get it:**
1. Change Budget to 5000
2. Re-solve LP
3. Capture new objective
4. Show it improved

**Use in report:** Section 5.2 (Additional Analysis)

---

### 📊 Additional Visualizations to Export

#### For Excel/Tables in Report:

1. **LP Results Table**
   - Click on the dataframe
   - Copy data
   - Paste into Excel
   - Format nicely

2. **Assignment Results Table**
   - Same process
   - Include in report

3. **Shipment Plan Table**
   - Export top 20 shipments
   - Create summary table

4. **Sensitivity Data**
   - Copy full sensitivity table
   - Create graph in Excel (optional)

---

## 🎓 REPORT WRITING TIPS

### How to Present Screenshots

#### Good Example:
```
Figure 1: Optimal Librarian-Hour Allocation

[Screenshot here]

The optimal solution allocates 30.00 hours to Slot 1 (8-9am) and 28.50 
hours to Slot 2 (9-10am), concentrating resources during peak morning 
hours when user efficiency is highest (6.0-7.0 users per hour).
```

#### Bad Example:
```
Here is the result:
[Screenshot]
```

### Interpretation Guidelines

**For LP Results:**
- State objective value clearly
- Explain which slots get most resources and why
- Connect to efficiency coefficients
- Mention constraint utilization

**For Assignment:**
- State total cost
- Highlight interesting pairings (e.g., lowest cost matches)
- Explain how it minimizes overall cost

**For Transportation:**
- State total cost
- Describe distribution patterns (nearby shipments)
- Mention dummy node handling

**For Sensitivity:**
- Identify sensitive vs. insensitive parameters
- Calculate marginal values
- Make recommendations (e.g., "hire more librarians")

---

## 🐛 TROUBLESHOOTING

### Problem: Application won't start

**Solution:**
```powershell
pip install --upgrade streamlit
streamlit run streamlit_app.py
```

### Problem: "Module not found" error

**Solution:**
```powershell
pip install -r requirements.txt --upgrade
```

### Problem: Charts not displaying

**Solution:**
```powershell
pip install plotly --upgrade
```

### Problem: Browser doesn't open

**Solution:**
- Manually open browser
- Go to `http://localhost:8501`
- Check firewall settings

### Problem: Slow performance

**Solution:**
- Reduce sensitivity analysis points to 5
- Close other browser tabs
- Restart Streamlit server

---

## ⚡ QUICK WORKFLOW FOR YOUR REPORT

### 30-Minute Screenshot Session:

1. **0-5 min**: Install and launch app
2. **5-10 min**: Solve LP, take 2 screenshots
3. **10-15 min**: Solve Assignment, take 2 screenshots
4. **15-20 min**: Solve Transportation, take 2 screenshots
5. **20-30 min**: Run 3 sensitivity analyses, take 4 screenshots

**Total: 10-12 screenshots in 30 minutes** ✅

### 2-Hour Report Writing:

1. **Hour 1**: 
   - Paste formulations from docs
   - Insert screenshots with captions
   - Create data tables

2. **Hour 2**:
   - Write interpretations
   - Add sensitivity analysis section
   - Paste code in appendix
   - Write conclusion

---

## 🎯 PARAMETER TESTING SUGGESTIONS

### Interesting Tests to Run:

#### Test 1: Budget Crisis
- Reduce Budget from 4000 → 3000
- See how objective drops
- Screenshot comparison

#### Test 2: Resource Abundance
- Increase all resources by 50%
- Check if objective improves
- Identify binding constraint

#### Test 3: Peak Hour Focus
- Increase Min Morning Hours to 60
- Forces more morning allocation
- Show impact on objective

#### Test 4: Unbalanced Transportation
- Set Supply S1 = 300
- Set Demand B1 = 50
- Show dummy node usage

#### Test 5: High-Cost Assignment
- Edit cost matrix: all costs = 9
- Re-solve
- Show total cost increases

---

## 📋 REPORT CHECKLIST

Before submission, ensure you have:

### Screenshots ✅
- [ ] LP solution with metrics
- [ ] LP bar chart
- [ ] Assignment results
- [ ] Assignment heatmap
- [ ] Transportation results
- [ ] Transportation heatmap
- [ ] Sensitivity setup
- [ ] Sensitivity results
- [ ] Parameter controls
- [ ] At least one custom test

### Captions ✅
- [ ] Every figure numbered (Figure 1, 2, 3...)
- [ ] Every figure has descriptive caption
- [ ] Every table numbered (Table 1, 2, 3...)
- [ ] Every table has descriptive caption

### Interpretations ✅
- [ ] LP results explained (why certain slots get more?)
- [ ] Assignment logic described
- [ ] Transportation patterns analyzed
- [ ] Sensitivity findings discussed
- [ ] Recommendations made

### Formatting ✅
- [ ] Screenshots are clear (not blurry)
- [ ] Screenshots are properly sized
- [ ] Text is readable in screenshots
- [ ] Colors are visible
- [ ] Professional layout

---

## 🌟 ADVANCED FEATURES (For Extra Credit)

### Feature 1: Multiple Sensitivity Runs
1. Run sensitivity for all 5 parameters
2. Create comparison table
3. Rank by sensitivity
4. Include in report

### Feature 2: Custom Scenario
1. Create "Weekend Scenario"
2. Reduce morning demand (different u values)
3. Increase afternoon/evening
4. Compare solutions

### Feature 3: Cost Optimization
1. Run LP with current budget
2. Note objective
3. Increase budget by $500
4. Calculate ROI per dollar

---

## 📞 FINAL TIPS FOR SUCCESS

### Do's ✅
- ✅ Take high-resolution screenshots
- ✅ Test all features before screenshot session
- ✅ Write captions for every figure
- ✅ Explain what numbers mean
- ✅ Run sensitivity on multiple parameters
- ✅ Compare results with baseline
- ✅ Make specific recommendations

### Don'ts ❌
- ❌ Don't just paste screenshots without explanation
- ❌ Don't use blurry or cut-off images
- ❌ Don't skip the sensitivity analysis
- ❌ Don't forget to show parameter changes
- ❌ Don't submit without testing the app
- ❌ Don't use default values without justification

---

## 🎉 YOU'RE READY!

You now have:
- ✅ Beautiful interactive web application
- ✅ Full control over all parameters
- ✅ Real-time sensitivity analysis
- ✅ Professional visualizations
- ✅ Complete screenshot guide
- ✅ Report writing framework

**Estimated time to complete project: 4-5 hours**
- 30 min: Installation and testing
- 30 min: Screenshots
- 2 hours: Report writing with formulations
- 1-2 hours: Formatting and finalization

**Good luck! 🚀📚**

---

## 📧 Command Reference Card

```powershell
# Install
pip install -r requirements.txt

# Run app
cd "d:\OR project\src"
streamlit run streamlit_app.py

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Stop app
Ctrl + C (in terminal)

# Clear cache (if needed)
streamlit cache clear
```

---

**Last Updated**: December 4, 2025  
**Version**: 2.0 (Streamlit Edition)  
**Status**: Production Ready ✅
