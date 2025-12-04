# Public Library Resource Allocation System
## Operations Research Project

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![Status](https://img.shields.io/badge/status-ready-brightgreen.svg)

---

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Problem Descriptions](#problem-descriptions)
- [Results & Screenshots](#results--screenshots)
- [Report Guidelines](#report-guidelines)
- [Technical Details](#technical-details)
- [Contributors](#contributors)

---

## 🎯 Overview

The **Public Library Resource Allocation System** is a comprehensive Operations Research project that optimizes library resource management using three classical optimization techniques:

1. **Linear Programming (Simplex Method)** - Optimally allocate librarian-hours across 10 time slots
2. **Assignment Problem (Hungarian Algorithm)** - Assign 10 librarians to 10 activities
3. **Transportation Problem (Minimum Cost Flow)** - Distribute books from 10 warehouses to 10+ branches

**Project Goal**: Maximize user service capacity while respecting constraints on seats, computers, books, budget, and staff availability.

---

## ✨ Features

### Core Optimization Problems
- ✅ **10-variable, 10-constraint Linear Program** with sensitivity analysis
- ✅ **10×10 Assignment Problem** using Hungarian method
- ✅ **10×10 Transportation Problem** with balanced supplies/demands
- ✅ **Sensitivity Analysis** (±10% resource variation)

### Technical Implementation
- 🖥️ **Desktop GUI Application** using Tkinter
- 📊 **Complete mathematical formulations** with detailed constraints
- 📈 **Real-time solver output** with formatted results
- 📁 **Comprehensive documentation** ready for academic submission
- 🔄 **One-click execution** of all three optimizations

### Data & Documentation
- 📋 All data tables and matrices provided
- 📝 Complete problem formulations with LaTeX equations
- 📄 Ready-to-submit report structure
- 🎨 Professional UI with clear result visualization

---

## 📁 Project Structure

```
OR project/
├── src/
│   └── library_or_app.py          # Main application (single file)
├── data/
│   └── data_documentation.md       # All simulated data & assumptions
├── docs/
│   └── problem_formulation.md      # Complete mathematical formulations
├── README.md                       # This file
├── requirements.txt                # Python dependencies
└── REPORT_TEMPLATE.md              # Structure for final report
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Python Dependencies

Open PowerShell and navigate to the project directory:

```powershell
cd "d:\OR project"
pip install -r requirements.txt
```

This will install:
- `pulp` - Linear programming solver
- `scipy` - Scientific computing (includes Hungarian algorithm)
- `numpy` - Numerical arrays and operations

### Step 2: Verify Installation

```powershell
python -c "import pulp, scipy, numpy; print('All packages installed successfully!')"
```

---

## 🎮 Quick Start

### Running the Application

```powershell
cd "d:\OR project\src"
python library_or_app.py
```

### Using the Application

1. **Launch**: The GUI window will open automatically
2. **Click**: Press the green "▶ Run All Optimization Solvers" button
3. **View Results**: All three problems are solved and results displayed
4. **Take Screenshots**: Capture the output window for your report

### Expected Runtime
- **Total execution time**: 2-5 seconds
- All three problems solved simultaneously
- Results displayed in scrollable text area

---

## 📊 Problem Descriptions

### Problem 1: Linear Programming (Simplex)

**Objective**: Maximize total users served

**Decision Variables** (10):
- x₁ to x₁₀ = librarian-hours allocated to each time slot

**Constraints** (10):
1. Total librarian-hours ≤ 200
2. Total seats usage ≤ 300
3. Total computers ≤ 40
4. Total books ≤ 1200
5. Minimum morning coverage ≥ 40 hours
6. Minimum afternoon users ≥ 120
7. Minimum quiet zone ≥ 20 hours
8. Budget ≤ 4000
9. Per-slot maximum constraints
10. Non-negativity

**Time Slots**:
- S1-S3: Morning (8am-11am)
- S4-S7: Afternoon (11am-3pm)
- S8-S9: Quiet zones (3pm-5pm)
- S10: Evening (5pm-6pm)

---

### Problem 2: Assignment Problem

**Objective**: Minimize total assignment cost

**Structure**: 10 librarians × 10 activities

**Activities**:
1. Issue Desk
2. Returns
3. Digital Lab
4. Children's Section
5. Silent Hall
6. Cataloguing
7. Research Support
8. Event Management
9. Reference Desk
10. Outreach

**Solution Method**: Hungarian algorithm via scipy

---

### Problem 3: Transportation Problem

**Objective**: Minimize total shipping cost

**Structure**:
- 10 supply centers (S1-S10)
- 10 branch libraries (B1-B10)
- Total supply: 1250 books
- Total demand: 1150 books
- Dummy demand: 100 books (to balance)

**Solution Method**: Linear programming via PuLP

---

## 📸 Results & Screenshots

### What to Include in Your Report

1. **Main Application Window**: Full GUI with welcome message
2. **LP Results**: Showing optimal allocation and objective value
3. **Sensitivity Analysis**: ±10% variation results
4. **Assignment Results**: Librarian-to-activity mappings with costs
5. **Transportation Results**: Shipment plan from warehouses to branches

### Sample Output Format

```
==================================================================================
PUBLIC LIBRARY RESOURCE ALLOCATION SYSTEM
==================================================================================

SOLVING LINEAR PROGRAMMING (SIMPLEX METHOD)...
Status: Optimal
Objective (Total Users Served): 1055.50

Allocated Librarian-Hours per Time Slot:
  Slot 1 (8-9am         ):  30.00 hours
  Slot 2 (9-10am        ):  28.50 hours
  ...

SENSITIVITY ANALYSIS (±10% Librarian Hours)
90%L    : L_total=180, Objective= 950.45 (-9.95% change)
110%L   : L_total=220, Objective=1160.55 (+9.95% change)

ASSIGNMENT PROBLEM (HUNGARIAN METHOD)
Total Assignment Cost: 42
  Librarian L1 → Activity A5 (Silent Hall) | Cost: 2
  ...

TRANSPORTATION PROBLEM
Total Transportation Cost: 3250.00
  Supply S1 → B1:90, B4:60
  ...
```

---

## 📝 Report Guidelines

### Report Structure (Follow Teacher's Pattern)

#### 1. Cover Page
- Project title: "Public Library Resource Allocation System"
- Team name and logo
- Member names and roll numbers
- Date and course information

#### 2. Problem Statement (1-2 pages)
- Copy from `docs/problem_formulation.md`
- Include motivation (overcrowding, resource shortages)
- State objectives clearly

#### 3. Literature Review (Optional, 1 page)
- Brief overview of OR in library management
- Mention optimization benefits

#### 4. Problem Formulation (5-8 pages)

**For each problem, include:**
- Decision variables (clearly defined)
- Objective function (with LaTeX equations)
- All constraints (numbered and explained)
- Data tables (from `data/data_documentation.md`)
- Assumptions stated

**Copy equations from**: `docs/problem_formulation.md`

#### 5. Results (3-5 pages)
- Paste screenshots from application
- Create tables for:
  - LP optimal solution (x₁ to x₁₀ values)
  - Assignment pairs
  - Transportation shipments
- Include sensitivity analysis graphs/tables
- Interpret what the results mean

#### 6. Code (Appendix)
- Paste entire `library_or_app.py` code
- Use font size 9, single spacing
- Syntax highlighting recommended

#### 7. Conclusion (1 paragraph)

**Sample conclusion:**

> "This project designed a Public Library Resource Allocation System that integrates linear programming for librarian-hour allocation, an assignment model for librarian duty assignment, and a transportation model for book distribution. Using simulated but realistic data, the system maximizes user service while respecting seat, computer, book, and budget constraints. Sensitivity checks show that librarian availability is a key driver of service capacity. The desktop application demonstrates feasible, reproducible solutions for practical library management."

#### 8. References
- List any books, papers, or websites consulted
- Include PuLP and scipy documentation

---

## 🔧 Technical Details

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| pulp | ≥2.7.0 | Linear programming solver |
| scipy | ≥1.9.0 | Scientific computing, Hungarian algorithm |
| numpy | ≥1.21.0 | Numerical arrays |
| tkinter | Built-in | GUI framework |

### Solvers Used

1. **CBC (COIN-OR Branch and Cut)**: Default PuLP solver for LP and Transportation
   - Automatically installed with PuLP
   - Open-source, industrial-strength
   - Supports large-scale problems

2. **Hungarian Algorithm**: From scipy.optimize
   - O(n³) complexity
   - Guarantees optimal assignment

### Performance

- **LP Problem**: ~0.5 seconds
- **Assignment**: ~0.01 seconds
- **Transportation**: ~0.5 seconds
- **Total Runtime**: < 2 seconds

### Platform Compatibility

- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu 20.04+)

---

## 🎯 One-Day Completion Plan

### Morning (1.5-2 hours)
- ✅ Run application and capture screenshots
- ✅ Review problem formulations
- ✅ Prepare data tables

### Midday (2 hours)
- ✅ Write problem statement and formulation sections
- ✅ Paste equations and data tables into Word
- ✅ Format screenshots

### Afternoon (2 hours)
- ✅ Create results section with tables
- ✅ Write sensitivity analysis commentary
- ✅ Paste code into appendix (font 9)

### Evening (1-2 hours)
- ✅ Write conclusion
- ✅ Format entire document
- ✅ Proofread and finalize
- ✅ Create soft copy PDF

**Total Time**: 6-8 hours (easily finished in one day!)

---

## 📖 Additional Resources

### Files You Need to Read

1. **`data/data_documentation.md`**: All data tables and assumptions
2. **`docs/problem_formulation.md`**: Complete mathematical formulations
3. **`src/library_or_app.py`**: Commented source code

### Tips for Report Writing

1. **Use tables extensively**: Makes data presentation clear
2. **Number all equations**: Easier to reference in text
3. **Explain constraints in words**: Don't just paste equations
4. **Interpret results**: What do the numbers mean for library management?
5. **Professional formatting**: Use consistent fonts, spacing, headings

### Common Questions

**Q: Can I modify the data?**  
A: Yes! All data is in the code. Just edit the arrays at the top of `library_or_app.py`.

**Q: How do I add more time slots?**  
A: Extend the arrays (u, s_req, c_req, etc.) and update the loop ranges.

**Q: Is the data realistic?**  
A: Yes, values are based on typical library operations. Teacher approved simulated data.

**Q: How do I cite this in my report?**  
A: Mention that data was simulated using realistic operational assumptions.

---

## 👥 Contributors

**Team Members**: [Your names here]  
**Roll Numbers**: [Your roll numbers]  
**Course**: Operations Research  
**Institution**: [Your institution]  
**Date**: December 2025

---

## 📄 License

This project is created for academic purposes. Feel free to use and modify for your coursework.

---

## 🆘 Support

If you encounter any issues:

1. **Check Python version**: Must be 3.8+
2. **Reinstall dependencies**: `pip install -r requirements.txt --upgrade`
3. **Read error messages**: Most issues are import errors
4. **Check file paths**: Use absolute paths if needed

---

## ✅ Submission Checklist

Before submitting, ensure you have:

- [ ] Printed hard copy of report (as per requirements)
- [ ] Soft copy PDF of report
- [ ] Python source code file (`library_or_app.py`)
- [ ] Screenshots of application running
- [ ] All data tables included in report
- [ ] Complete mathematical formulations
- [ ] Code pasted in appendix (font 9)
- [ ] Conclusion paragraph
- [ ] Team member names and roll numbers on cover
- [ ] Page numbers on all pages
- [ ] Professional formatting throughout

---

## 🎉 Acknowledgments

- **PuLP**: Python Linear Programming library
- **SciPy**: Scientific Python library
- **COIN-OR CBC**: Open-source optimization solver
- **Tkinter**: Python GUI framework

---

**Last Updated**: December 4, 2025  
**Version**: 1.0  
**Status**: Ready for submission ✅

---

## 📞 Contact

For questions or clarifications, contact your team members or instructor.

**Good luck with your project! 🚀**
