# library_or_app.py
# Public Library Resource Allocation System
# Integrates LP (Simplex), Assignment (Hungarian), and Transportation problems

import tkinter as tk
from tkinter import scrolledtext, messagebox
import pulp
import numpy as np
from scipy.optimize import linear_sum_assignment

# ---------------------------
# Simulated Data (from plan)
# ---------------------------
L_tot = 200
Seats_tot = 300
Computers_tot = 40
Books_tot = 1200
Budget = 4000
cost_lh = 10

u = np.array([5.0,6.0,7.0,6.5,4.0,4.5,6.0,5.5,5.0,4.2])  # users per librarian-hour
s_req = np.array([1.6,1.8,2.0,1.8,1.2,1.2,1.6,1.4,1.4,1.3])
c_req = np.array([0.2,0.25,0.3,0.25,0.15,0.15,0.2,0.15,0.15,0.12])
b_req = np.array([3,4,5,4,2,2,3,2,2,1])
x_max = np.array([30,30,30,25,20,20,25,20,20,20])

L_minMorning = 40
MinCoverageAfternoon = 120
Q_min = 20

# Assignment cost matrix (10x10)
assign_cost = np.array([
 [3,7,9,4,2,8,6,5,4,6],
 [5,6,8,5,3,7,5,6,6,5],
 [4,8,6,6,7,5,5,4,7,6],
 [6,4,7,8,5,6,4,3,8,7],
 [7,5,6,5,4,9,6,7,5,4],
 [4,6,5,7,3,6,6,5,6,8],
 [6,5,4,6,7,6,5,6,3,7],
 [5,7,8,4,6,5,7,5,4,6],
 [6,4,5,6,7,6,5,6,4,5],
 [5,6,7,5,6,4,8,7,6,5]
])

# Transportation costs (10x10)
costs = np.array([
 [2,3,4,3,5,3,4,3,6,5],
 [3,2,4,5,3,4,5,4,5,6],
 [4,3,2,3,4,3,5,4,6,5],
 [3,4,3,2,4,3,4,5,6,4],
 [5,3,4,4,2,5,4,3,5,6],
 [4,4,3,5,5,2,6,4,4,5],
 [3,5,4,4,5,6,2,3,5,4],
 [4,3,4,5,3,4,5,2,6,5],
 [5,4,6,6,5,4,5,6,2,4],
 [4,5,5,4,6,5,4,5,3,2]
])

supplies = np.array([150,120,130,140,110,100,125,115,135,120])
demands = np.array([90,110,120,100,130,95,125,105,150,125])

# balance supplies & demands (add dummy demand if needed)
supply_sum = supplies.sum()
demand_sum = demands.sum()
if supply_sum > demand_sum:
    # add dummy branch = last column (index 10) — we'll pad costs and demands
    dummy = supply_sum - demand_sum
    demands = np.append(demands, dummy)
    costs = np.hstack([costs, np.zeros((10,1))])  # zero cost to dummy
elif demand_sum > supply_sum:
    # add dummy supply (append a row)
    dummy = demand_sum - supply_sum
    supplies = np.append(supplies, dummy)
    costs = np.vstack([costs, np.zeros((1,10))])

# ---------------------------
# LP Solver (Simplex) using PuLP
# ---------------------------
def solve_simplex(Ltotal=L_tot, verbose=False):
    prob = pulp.LpProblem("LibraryAllocation", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x_{j+1}", lowBound=0, upBound=float(x_max[j])) for j in range(10)]
    # Objective
    prob += pulp.lpSum([u[j]*x[j] for j in range(10)])
    # Constraints
    prob += pulp.lpSum([x[j] for j in range(10)]) <= Ltotal, "TotalLibrarianHours"
    prob += pulp.lpSum([s_req[j]*x[j] for j in range(10)]) <= Seats_tot, "TotalSeats"
    prob += pulp.lpSum([c_req[j]*x[j] for j in range(10)]) <= Computers_tot, "TotalComputers"
    prob += pulp.lpSum([b_req[j]*x[j] for j in range(10)]) <= Books_tot, "TotalBooks"
    prob += (x[0]+x[1]+x[2]) >= L_minMorning, "MinMorning"
    prob += pulp.lpSum([u[j]*x[j] for j in range(3,7)]) >= MinCoverageAfternoon, "MinAfternoonCoverage"
    prob += (x[7] + x[8]) >= Q_min, "QuietZoneMin"
    # Budget constraint simplified
    prob += pulp.lpSum([cost_lh * x[j] for j in range(10)]) <= Budget, "Budget"
    # slot max constraints already enforced by upBound in variable
    # Solve
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    status = pulp.LpStatus[prob.status]
    objective = pulp.value(prob.objective)
    sol = [v.varValue for v in x]
    # collect shadow prices by re-solving perturbed RHS (simple sensitivity approx)
    return {"status": status, "objective": objective, "x": sol, "prob": prob}

# Sensitivity check (±10% of L_tot)
def sensitivity_check():
    results = {}
    for change in [-0.1, 0.1]:
        newL = int(L_tot * (1 + change))
        r = solve_simplex(Ltotal=newL)
        results[f"{int((1+change)*100)}%L"] = {"L_total": newL, "objective": r["objective"], "x": r["x"]}
    return results

# ---------------------------
# Assignment solver (Hungarian)
# ---------------------------
def solve_assignment():
    row_ind, col_ind = linear_sum_assignment(assign_cost)
    total_cost = assign_cost[row_ind, col_ind].sum()
    assignments = list(zip(row_ind+1, col_ind+1))  # 1-based index
    return {"assignments": assignments, "total_cost": int(total_cost)}

# ---------------------------
# Transportation solver (PuLP)
# ---------------------------
def solve_transport():
    n_sup = len(supplies)
    n_dem = len(demands)
    prob = pulp.LpProblem("Transport", pulp.LpMinimize)
    y = pulp.LpVariable.dicts("y", (range(n_sup), range(n_dem)), lowBound=0, cat="Continuous")
    # Objective
    prob += pulp.lpSum([costs[i][j] * y[i][j] for i in range(n_sup) for j in range(n_dem)])
    # Supply constraints
    for i in range(n_sup):
        prob += pulp.lpSum([y[i][j] for j in range(n_dem)]) <= supplies[i]
    # Demand constraints
    for j in range(n_dem):
        prob += pulp.lpSum([y[i][j] for i in range(n_sup)]) >= demands[j]
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    status = pulp.LpStatus[prob.status]
    obj = pulp.value(prob.objective)
    shipments = np.zeros((n_sup, n_dem), dtype=float)
    for i in range(n_sup):
        for j in range(n_dem):
            shipments[i,j] = y[i][j].varValue if y[i][j].varValue is not None else 0.0
    return {"status": status, "objective": obj, "shipments": shipments}

# ---------------------------
# Tkinter UI
# ---------------------------
def run_all():
    out.delete('1.0', tk.END)
    out.insert(tk.END, "=" * 80 + "\n")
    out.insert(tk.END, "PUBLIC LIBRARY RESOURCE ALLOCATION SYSTEM\n")
    out.insert(tk.END, "Operations Research Project\n")
    out.insert(tk.END, "=" * 80 + "\n\n")
    
    out.insert(tk.END, "SOLVING LINEAR PROGRAMMING (SIMPLEX METHOD)...\n")
    out.insert(tk.END, "-" * 80 + "\n")
    lp_res = solve_simplex()
    out.insert(tk.END, f"Status: {lp_res['status']}\n")
    out.insert(tk.END, f"Objective (Total Users Served): {lp_res['objective']:.2f}\n\n")
    out.insert(tk.END, "Allocated Librarian-Hours per Time Slot:\n")
    slot_names = ["8-9am", "9-10am", "10-11am", "11-12pm", "12-1pm", 
                  "1-2pm", "2-3pm", "3-4pm(Quiet)", "4-5pm(Quiet)", "5-6pm"]
    for i, val in enumerate(lp_res['x'], start=1):
        out.insert(tk.END, f"  Slot {i} ({slot_names[i-1]:15s}): {val:6.2f} hours\n")
    
    total_hours = sum(lp_res['x'])
    out.insert(tk.END, f"\nTotal Librarian-Hours Allocated: {total_hours:.2f} / {L_tot}\n")
    
    out.insert(tk.END, "\n" + "=" * 80 + "\n")
    out.insert(tk.END, "SENSITIVITY ANALYSIS (±10% Librarian Hours)\n")
    out.insert(tk.END, "-" * 80 + "\n")
    sens = sensitivity_check()
    out.insert(tk.END, f"Baseline (100%): L_total={L_tot}, Objective={lp_res['objective']:.2f}\n")
    for k,v in sens.items():
        change = ((v['objective'] - lp_res['objective']) / lp_res['objective']) * 100
        out.insert(tk.END, f"{k:8s}: L_total={v['L_total']:3d}, Objective={v['objective']:7.2f} ({change:+.2f}% change)\n")
    
    out.insert(tk.END, "\n" + "=" * 80 + "\n")
    out.insert(tk.END, "SOLVING ASSIGNMENT PROBLEM (HUNGARIAN METHOD)...\n")
    out.insert(tk.END, "-" * 80 + "\n")
    asg = solve_assignment()
    out.insert(tk.END, f"Total Assignment Cost (Minimized): {asg['total_cost']}\n\n")
    out.insert(tk.END, "Optimal Librarian-to-Activity Assignments:\n")
    activity_names = ["Issue Desk", "Returns", "Digital Lab", "Children's Section", "Silent Hall",
                     "Cataloguing", "Research Support", "Event Management", "Reference Desk", "Outreach"]
    for r,c in sorted(asg['assignments']):
        cost_val = assign_cost[r-1, c-1]
        out.insert(tk.END, f"  Librarian L{r} → Activity A{c} ({activity_names[c-1]:20s}) | Cost: {cost_val}\n")
    
    out.insert(tk.END, "\n" + "=" * 80 + "\n")
    out.insert(tk.END, "SOLVING TRANSPORTATION PROBLEM (MINIMUM COST FLOW)...\n")
    out.insert(tk.END, "-" * 80 + "\n")
    tr = solve_transport()
    out.insert(tk.END, f"Status: {tr['status']}\n")
    out.insert(tk.END, f"Total Transportation Cost (Minimized): {tr['objective']:.2f}\n\n")
    out.insert(tk.END, "Book Distribution from Supply Centers to Branch Libraries:\n")
    out.insert(tk.END, "(Showing non-zero shipments only)\n\n")
    shp = tr['shipments']
    for i in range(shp.shape[0]):
        shipment_str = []
        for j in range(shp.shape[1]):
            if shp[i,j] > 0.5:  # Only show non-zero shipments
                if j < 10:
                    shipment_str.append(f"B{j+1}:{int(shp[i,j])}")
                else:
                    shipment_str.append(f"Dummy:{int(shp[i,j])}")
        if shipment_str:
            out.insert(tk.END, f"  Supply S{i+1} → {', '.join(shipment_str)}\n")
    
    out.insert(tk.END, "\n" + "=" * 80 + "\n")
    out.insert(tk.END, "ALL OPTIMIZATIONS COMPLETED SUCCESSFULLY!\n")
    out.insert(tk.END, "=" * 80 + "\n")
    out.see(tk.END)
    messagebox.showinfo("Success", "All optimization problems solved successfully!")

# Create main window
root = tk.Tk()
root.title("Public Library OR Solver - Operations Research Project")
root.geometry("900x650")

# Header frame
header_frame = tk.Frame(root, bg="#2c3e50", pady=10)
header_frame.pack(fill=tk.X)

title_label = tk.Label(header_frame, text="Public Library Resource Allocation System", 
                       font=("Arial", 16, "bold"), bg="#2c3e50", fg="white")
title_label.pack()

subtitle_label = tk.Label(header_frame, text="Linear Programming | Assignment | Transportation", 
                         font=("Arial", 10), bg="#2c3e50", fg="#ecf0f1")
subtitle_label.pack()

# Main frame
frm = tk.Frame(root, padx=10, pady=10)
frm.pack(fill=tk.BOTH, expand=True)

# Button frame
btn_frame = tk.Frame(frm)
btn_frame.pack(pady=10)

btn = tk.Button(btn_frame, text="▶ Run All Optimization Solvers", command=run_all,
               font=("Arial", 12, "bold"), bg="#27ae60", fg="white", 
               padx=20, pady=10, cursor="hand2")
btn.pack()

# Output text area
output_frame = tk.Frame(frm)
output_frame.pack(fill=tk.BOTH, expand=True)

out = scrolledtext.ScrolledText(output_frame, width=100, height=30, 
                                font=("Consolas", 9), bg="#f8f9fa")
out.pack(fill=tk.BOTH, expand=True)

# Initial message
out.insert(tk.END, "Welcome to the Public Library Resource Allocation System\n")
out.insert(tk.END, "=" * 80 + "\n\n")
out.insert(tk.END, "This application solves three optimization problems:\n\n")
out.insert(tk.END, "1. LINEAR PROGRAMMING (Simplex Method)\n")
out.insert(tk.END, "   - Optimally allocates librarian hours across 10 time slots\n")
out.insert(tk.END, "   - Maximizes total users served\n")
out.insert(tk.END, "   - Subject to: seats, computers, books, budget constraints\n\n")
out.insert(tk.END, "2. ASSIGNMENT PROBLEM (Hungarian Method)\n")
out.insert(tk.END, "   - Assigns 10 librarians to 10 activities\n")
out.insert(tk.END, "   - Minimizes total assignment cost\n\n")
out.insert(tk.END, "3. TRANSPORTATION PROBLEM (Minimum Cost Flow)\n")
out.insert(tk.END, "   - Distributes books from 10 supply centers to 10+ branches\n")
out.insert(tk.END, "   - Minimizes total transportation cost\n\n")
out.insert(tk.END, "Click the button above to run all solvers!\n")
out.insert(tk.END, "=" * 80 + "\n")

root.mainloop()
