
import streamlit as st
import pulp
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
import plotly.graph_objects as go
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Library Resource Allocation System",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #e3f2fd 0%, #bbdefb 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.3rem;
        font-weight: 600;
        color: #2c3e50;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border-left: 4px solid #17a2b8;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for data persistence
def init_session_state():
    if 'initialized' not in st.session_state:
        # LP Data
        st.session_state.L_tot = 200
        st.session_state.Seats_tot = 300
        st.session_state.Computers_tot = 40
        st.session_state.Books_tot = 1200
        st.session_state.Budget = 4000
        st.session_state.cost_lh = 10
        st.session_state.L_minMorning = 40
        st.session_state.MinCoverageAfternoon = 120
        st.session_state.Q_min = 20
        
        # Slot data
        st.session_state.u = np.array([5.0,6.0,7.0,6.5,4.0,4.5,6.0,5.5,5.0,4.2])
        st.session_state.s_req = np.array([1.6,1.8,2.0,1.8,1.2,1.2,1.6,1.4,1.4,1.3])
        st.session_state.c_req = np.array([0.2,0.25,0.3,0.25,0.15,0.15,0.2,0.15,0.15,0.12])
        st.session_state.b_req = np.array([3,4,5,4,2,2,3,2,2,1])
        st.session_state.x_max = np.array([30,30,30,25,20,20,25,20,20,20])
        
        # Assignment data
        st.session_state.assign_cost = np.array([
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
        
        # Transportation data
        st.session_state.costs = np.array([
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
        st.session_state.supplies = np.array([150,120,130,140,110,100,125,115,135,120])
        st.session_state.demands = np.array([90,110,120,100,130,95,125,105,150,125])
        
        st.session_state.initialized = True

init_session_state()

# Slot names
slot_names = ["8-9am", "9-10am", "10-11am", "11am-12pm", "12-1pm", 
              "1-2pm", "2-3pm", "3-4pm(Quiet)", "4-5pm(Quiet)", "5-6pm"]
activity_names = ["Issue Desk", "Returns", "Digital Lab", "Children's Section", "Silent Hall",
                 "Cataloguing", "Research Support", "Event Management", "Reference Desk", "Outreach"]

# =======================
# SOLVER FUNCTIONS
# =======================

def solve_simplex(Ltotal, Seats_tot, Computers_tot, Books_tot, Budget, cost_lh,
                  u, s_req, c_req, b_req, x_max, L_minMorning, MinCoverageAfternoon, Q_min):
    """Solve the LP problem with given parameters"""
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
    prob += pulp.lpSum([cost_lh * x[j] for j in range(10)]) <= Budget, "Budget"
    
    # Solve
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    status = pulp.LpStatus[prob.status]
    objective = pulp.value(prob.objective) if prob.status == 1 else 0
    sol = [v.varValue if v.varValue else 0 for v in x]
    
    return {"status": status, "objective": objective, "x": sol, "prob": prob}

def solve_assignment(assign_cost):
    """Solve assignment problem"""
    row_ind, col_ind = linear_sum_assignment(assign_cost)
    total_cost = assign_cost[row_ind, col_ind].sum()
    assignments = list(zip(row_ind+1, col_ind+1))
    return {"assignments": assignments, "total_cost": int(total_cost), 
            "row_ind": row_ind, "col_ind": col_ind}

def solve_transport(costs, supplies, demands):
    """Solve transportation problem"""
    # Balance if needed
    supply_sum = supplies.sum()
    demand_sum = demands.sum()
    costs_copy = costs.copy()
    supplies_copy = supplies.copy()
    demands_copy = demands.copy()
    
    if supply_sum > demand_sum:
        dummy = supply_sum - demand_sum
        demands_copy = np.append(demands_copy, dummy)
        costs_copy = np.hstack([costs_copy, np.zeros((len(supplies),1))])
    elif demand_sum > supply_sum:
        dummy = demand_sum - supply_sum
        supplies_copy = np.append(supplies_copy, dummy)
        costs_copy = np.vstack([costs_copy, np.zeros((1, len(demands)))])
    
    n_sup = len(supplies_copy)
    n_dem = len(demands_copy)
    prob = pulp.LpProblem("Transport", pulp.LpMinimize)
    y = pulp.LpVariable.dicts("y", (range(n_sup), range(n_dem)), lowBound=0, cat="Continuous")
    
    # Objective
    prob += pulp.lpSum([costs_copy[i][j] * y[i][j] for i in range(n_sup) for j in range(n_dem)])
    
    # Supply constraints
    for i in range(n_sup):
        prob += pulp.lpSum([y[i][j] for j in range(n_dem)]) <= supplies_copy[i]
    
    # Demand constraints
    for j in range(n_dem):
        prob += pulp.lpSum([y[i][j] for i in range(n_sup)]) >= demands_copy[j]
    
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    status = pulp.LpStatus[prob.status]
    obj = pulp.value(prob.objective) if prob.status == 1 else 0
    
    shipments = np.zeros((n_sup, n_dem), dtype=float)
    for i in range(n_sup):
        for j in range(n_dem):
            shipments[i,j] = y[i][j].varValue if y[i][j].varValue is not None else 0.0
    
    return {"status": status, "objective": obj, "shipments": shipments}

# =======================
# HEADER
# =======================

st.markdown('<div class="main-header">📚 Public Library Resource Allocation System</div>', unsafe_allow_html=True)
st.markdown('<p style="text-align:center; font-size:1.1rem; color:#555;">Operations Research Project | Linear Programming · Assignment · Transportation</p>', unsafe_allow_html=True)

# =======================
# SIDEBAR - PARAMETER CONTROLS
# =======================

with st.sidebar:
    st.header("⚙️ Parameter Controls")
    
    tab1, tab2, tab3 = st.tabs(["📊 LP Params", "👥 Assignment", "🚚 Transport"])
    
    with tab1:
        st.subheader("Resource Constraints")
        st.session_state.L_tot = st.number_input("Total Librarian-Hours", 
                                                  min_value=50, max_value=500, 
                                                  value=st.session_state.L_tot, step=10)
        st.session_state.Seats_tot = st.number_input("Total Seats", 
                                                       min_value=100, max_value=1000, 
                                                       value=st.session_state.Seats_tot, step=10)
        st.session_state.Computers_tot = st.number_input("Total Computers", 
                                                           min_value=10, max_value=100, 
                                                           value=st.session_state.Computers_tot, step=5)
        st.session_state.Books_tot = st.number_input("Total Books", 
                                                       min_value=500, max_value=5000, 
                                                       value=st.session_state.Books_tot, step=100)
        st.session_state.Budget = st.number_input("Budget", 
                                                    min_value=1000, max_value=10000, 
                                                    value=st.session_state.Budget, step=100)
        
        st.subheader("Policy Constraints")
        st.session_state.L_minMorning = st.slider("Min Morning Hours", 0, 100, 
                                                    st.session_state.L_minMorning)
        st.session_state.MinCoverageAfternoon = st.slider("Min Afternoon Users", 0, 300, 
                                                            st.session_state.MinCoverageAfternoon)
        st.session_state.Q_min = st.slider("Min Quiet Zone Hours", 0, 50, 
                                             st.session_state.Q_min)
    
    with tab2:
        st.subheader("Edit Assignment Costs")
        st.info("📝 Modify the cost matrix below")
        
        if st.checkbox("Show Cost Editor"):
            df_assign = pd.DataFrame(
                st.session_state.assign_cost,
                index=[f"L{i+1}" for i in range(10)],
                columns=[f"A{j+1}" for j in range(10)]
            )
            edited_df = st.data_editor(df_assign, use_container_width=True)
            if st.button("Apply Assignment Changes"):
                st.session_state.assign_cost = edited_df.values
                st.success("✅ Assignment costs updated!")
    
    with tab3:
        st.subheader("Transportation Data")
        
        st.markdown("**Supplies (S1-S10)**")
        supply_cols = st.columns(2)
        for i in range(10):
            with supply_cols[i % 2]:
                st.session_state.supplies[i] = st.number_input(
                    f"S{i+1}", min_value=0, max_value=500, 
                    value=int(st.session_state.supplies[i]), key=f"sup_{i}"
                )
        
        st.markdown("**Demands (B1-B10)**")
        demand_cols = st.columns(2)
        for i in range(10):
            with demand_cols[i % 2]:
                st.session_state.demands[i] = st.number_input(
                    f"B{i+1}", min_value=0, max_value=500, 
                    value=int(st.session_state.demands[i]), key=f"dem_{i}"
                )

# =======================
# MAIN CONTENT - TABS
# =======================

main_tab1, main_tab2, main_tab3, main_tab4 = st.tabs([
    "🎯 Linear Programming", 
    "👥 Assignment Problem", 
    "🚚 Transportation Problem",
    "📊 Sensitivity Analysis"
])

# =======================
# TAB 1: LINEAR PROGRAMMING
# =======================

with main_tab1:
    st.header("Linear Programming - Resource Allocation")
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.subheader("Current Parameters")
        st.metric("Librarian-Hours", st.session_state.L_tot)
        st.metric("Seats", st.session_state.Seats_tot)
        st.metric("Computers", st.session_state.Computers_tot)
        st.metric("Books", st.session_state.Books_tot)
        st.metric("Budget", f"${st.session_state.Budget}")
    
    with col1:
        if st.button("🚀 Solve LP Problem", type="primary", use_container_width=True):
            with st.spinner("Solving..."):
                result = solve_simplex(
                    st.session_state.L_tot, st.session_state.Seats_tot,
                    st.session_state.Computers_tot, st.session_state.Books_tot,
                    st.session_state.Budget, st.session_state.cost_lh,
                    st.session_state.u, st.session_state.s_req,
                    st.session_state.c_req, st.session_state.b_req,
                    st.session_state.x_max, st.session_state.L_minMorning,
                    st.session_state.MinCoverageAfternoon, st.session_state.Q_min
                )
                
                st.session_state.lp_result = result
            
            if result['status'] == 'Optimal':
                st.markdown('<div class="success-box"><strong>✅ Optimal Solution Found!</strong></div>', 
                           unsafe_allow_html=True)
                
                # Metrics
                col_m1, col_m2, col_m3 = st.columns(3)
                with col_m1:
                    st.metric("Total Users Served", f"{result['objective']:.2f}", 
                             delta="Maximized", delta_color="normal")
                with col_m2:
                    total_hours = sum(result['x'])
                    st.metric("Total Hours Used", f"{total_hours:.2f}", 
                             delta=f"{(total_hours/st.session_state.L_tot)*100:.1f}% of capacity")
                with col_m3:
                    st.metric("Status", result['status'], delta="Success", delta_color="off")
                
                # Results table
                st.subheader("📊 Optimal Allocation")
                df_results = pd.DataFrame({
                    'Time Slot': slot_names,
                    'Allocated Hours': [f"{x:.2f}" for x in result['x']],
                    'Users Served': [f"{st.session_state.u[i] * result['x'][i]:.2f}" for i in range(10)],
                    'Efficiency (users/hr)': st.session_state.u
                })
                st.dataframe(df_results, use_container_width=True)
                
                # Visualization
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=slot_names,
                    y=result['x'],
                    marker_color='steelblue',
                    text=[f"{x:.1f}" for x in result['x']],
                    textposition='auto',
                    name='Allocated Hours'
                ))
                fig.update_layout(
                    title="Librarian-Hours Allocation by Time Slot",
                    xaxis_title="Time Slot",
                    yaxis_title="Hours",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
            else:
                st.error(f"❌ Problem Status: {result['status']}")

# =======================
# TAB 2: ASSIGNMENT PROBLEM
# =======================

with main_tab2:
    st.header("Assignment Problem - Librarian to Activity Matching")
    
    if st.button("🚀 Solve Assignment Problem", type="primary", use_container_width=True):
        with st.spinner("Solving..."):
            result = solve_assignment(st.session_state.assign_cost)
            st.session_state.assign_result = result
        
        st.markdown('<div class="success-box"><strong>✅ Optimal Assignment Found!</strong></div>', 
                   unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        
        with col2:
            st.metric("Total Cost", result['total_cost'], delta="Minimized", delta_color="inverse")
            st.metric("Assignments", "10/10", delta="Complete")
        
        with col1:
            st.subheader("📋 Optimal Assignment")
            df_assign_result = pd.DataFrame({
                'Librarian': [f"L{r}" for r, c in result['assignments']],
                'Activity': [f"A{c}" for r, c in result['assignments']],
                'Activity Name': [activity_names[c-1] for r, c in result['assignments']],
                'Cost': [st.session_state.assign_cost[r-1, c-1] for r, c in result['assignments']]
            })
            st.dataframe(df_assign_result, use_container_width=True)
        
        # Visualization - Assignment Matrix
        st.subheader("🎯 Assignment Matrix Visualization")
        assignment_matrix = np.zeros((10, 10))
        for r, c in result['assignments']:
            assignment_matrix[r-1, c-1] = 1
        
        fig = go.Figure(data=go.Heatmap(
            z=assignment_matrix,
            x=[f"A{i+1}" for i in range(10)],
            y=[f"L{i+1}" for i in range(10)],
            colorscale=[[0, 'lightgray'], [1, 'green']],
            showscale=False,
            text=[[f"Cost: {st.session_state.assign_cost[i,j]}" if assignment_matrix[i,j] == 1 else "" 
                   for j in range(10)] for i in range(10)],
            texttemplate="%{text}",
            textfont={"size":10},
            hovertemplate='Librarian: %{y}<br>Activity: %{x}<br>%{text}<extra></extra>'
        ))
        fig.update_layout(
            title="Assignment Matrix (Green = Assigned)",
            xaxis_title="Activities",
            yaxis_title="Librarians",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)

# =======================
# TAB 3: TRANSPORTATION PROBLEM
# =======================

with main_tab3:
    st.header("Transportation Problem - Book Distribution")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Supply", st.session_state.supplies.sum())
    with col2:
        st.metric("Total Demand", st.session_state.demands.sum())
    
    if st.button("🚀 Solve Transportation Problem", type="primary", use_container_width=True):
        with st.spinner("Solving..."):
            result = solve_transport(st.session_state.costs, 
                                   st.session_state.supplies, 
                                   st.session_state.demands)
            st.session_state.transport_result = result
        
        if result['status'] == 'Optimal':
            st.markdown('<div class="success-box"><strong>✅ Optimal Distribution Plan Found!</strong></div>', 
                       unsafe_allow_html=True)
            
            st.metric("Total Transportation Cost", f"{result['objective']:.2f}", 
                     delta="Minimized", delta_color="inverse")
            
            # Show shipments
            st.subheader("📦 Shipment Plan")
            shipments_data = []
            for i in range(len(st.session_state.supplies)):
                for j in range(len(st.session_state.demands)):
                    if result['shipments'][i, j] > 0.5:
                        shipments_data.append({
                            'From': f"S{i+1}",
                            'To': f"B{j+1}",
                            'Quantity': int(result['shipments'][i, j]),
                            'Unit Cost': st.session_state.costs[i, j],
                            'Total Cost': int(result['shipments'][i, j] * st.session_state.costs[i, j])
                        })
            
            df_shipments = pd.DataFrame(shipments_data)
            st.dataframe(df_shipments, use_container_width=True)
            
            # Visualization - Heatmap
            st.subheader("🗺️ Distribution Heatmap")
            fig = go.Figure(data=go.Heatmap(
                z=result['shipments'][:10, :10],
                x=[f"B{i+1}" for i in range(10)],
                y=[f"S{i+1}" for i in range(10)],
                colorscale='Blues',
                text=result['shipments'][:10, :10],
                texttemplate="%{text:.0f}",
                textfont={"size":10},
                hovertemplate='From: %{y}<br>To: %{x}<br>Quantity: %{z:.0f}<extra></extra>'
            ))
            fig.update_layout(
                title="Book Distribution from Supplies to Branches",
                xaxis_title="Branch Libraries",
                yaxis_title="Supply Centers",
                height=500
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.error(f"❌ Problem Status: {result['status']}")

# =======================
# TAB 4: SENSITIVITY ANALYSIS
# =======================

with main_tab4:
    st.header("Sensitivity Analysis")
    
    st.markdown('<div class="info-box">🔍 Analyze how changes in parameters affect the optimal solution</div>', 
               unsafe_allow_html=True)
    
    st.subheader("Parameter to Analyze")
    param_choice = st.selectbox(
        "Select Parameter",
        ["Librarian-Hours", "Seats", "Computers", "Books", "Budget"]
    )
    
    col1, col2 = st.columns(2)
    with col1:
        min_pct = st.slider("Minimum % Change", -50, 0, -20, 5)
    with col2:
        max_pct = st.slider("Maximum % Change", 0, 100, 20, 5)
    
    num_points = st.slider("Number of Test Points", 5, 20, 10)
    
    if st.button("🔬 Run Sensitivity Analysis", type="primary", use_container_width=True):
        with st.spinner("Running analysis..."):
            param_map = {
                "Librarian-Hours": "L_tot",
                "Seats": "Seats_tot",
                "Computers": "Computers_tot",
                "Books": "Books_tot",
                "Budget": "Budget"
            }
            
            param_key = param_map[param_choice]
            base_value = getattr(st.session_state, param_key)
            
            test_values = np.linspace(
                base_value * (1 + min_pct/100),
                base_value * (1 + max_pct/100),
                num_points
            )
            
            results = []
            for val in test_values:
                # Temporarily modify parameter
                temp_params = {
                    'L_tot': st.session_state.L_tot,
                    'Seats_tot': st.session_state.Seats_tot,
                    'Computers_tot': st.session_state.Computers_tot,
                    'Books_tot': st.session_state.Books_tot,
                    'Budget': st.session_state.Budget
                }
                temp_params[param_key] = val
                
                result = solve_simplex(
                    temp_params['L_tot'], temp_params['Seats_tot'],
                    temp_params['Computers_tot'], temp_params['Books_tot'],
                    temp_params['Budget'], st.session_state.cost_lh,
                    st.session_state.u, st.session_state.s_req,
                    st.session_state.c_req, st.session_state.b_req,
                    st.session_state.x_max, st.session_state.L_minMorning,
                    st.session_state.MinCoverageAfternoon, st.session_state.Q_min
                )
                
                results.append({
                    'Parameter Value': val,
                    'Objective': result['objective'],
                    '% Change': ((val - base_value) / base_value) * 100
                })
            
            df_sensitivity = pd.DataFrame(results)
            
            # Display results
            st.subheader("📈 Sensitivity Results")
            
            # Summary metrics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Base Objective", f"{df_sensitivity.loc[df_sensitivity['% Change'].abs().idxmin(), 'Objective']:.2f}")
            with col2:
                best_obj = df_sensitivity['Objective'].max()
                st.metric("Best Objective", f"{best_obj:.2f}", 
                         delta=f"+{((best_obj/df_sensitivity['Objective'].min() - 1)*100):.1f}%")
            with col3:
                worst_obj = df_sensitivity['Objective'].min()
                st.metric("Worst Objective", f"{worst_obj:.2f}")
            
            # Data table
            st.dataframe(df_sensitivity.style.format({
                'Parameter Value': '{:.2f}',
                'Objective': '{:.2f}',
                '% Change': '{:.2f}%'
            }), use_container_width=True)
            
            # Visualization
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=df_sensitivity['% Change'],
                y=df_sensitivity['Objective'],
                mode='lines+markers',
                marker=dict(size=10, color='steelblue'),
                line=dict(width=2, color='steelblue'),
                name='Objective Value'
            ))
            
            # Add baseline vertical line
            fig.add_vline(x=0, line_dash="dash", line_color="red", 
                         annotation_text="Baseline", annotation_position="top")
            
            fig.update_layout(
                title=f"Sensitivity Analysis: {param_choice} vs Objective Value",
                xaxis_title=f"% Change in {param_choice}",
                yaxis_title="Total Users Served",
                height=500,
                hovermode='x unified'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Interpretation
            st.subheader("💡 Interpretation")
            slope = (df_sensitivity['Objective'].iloc[-1] - df_sensitivity['Objective'].iloc[0]) / (df_sensitivity['% Change'].iloc[-1] - df_sensitivity['% Change'].iloc[0])
            
            if abs(slope) > 5:
                sensitivity = "highly sensitive"
            elif abs(slope) > 2:
                sensitivity = "moderately sensitive"
            else:
                sensitivity = "slightly sensitive"
            
            st.info(f"""
            The objective function is **{sensitivity}** to changes in {param_choice}.
            
            - A 1% increase in {param_choice} changes the objective by approximately {slope:.2f} users.
            - The relationship appears {"linear" if abs(slope) > 1 else "non-linear"}.
            - {"Increasing" if slope > 0 else "Decreasing"} this parameter {"improves" if slope > 0 else "worsens"} the solution.
            """)

# =======================
# FOOTER
# =======================

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p><strong>Public Library Resource Allocation System</strong></p>
    <p>Operations Research Project | Built with Streamlit</p>
    <p>📚 Optimize · 📊 Analyze · 🚀 Deploy</p>
</div>
""", unsafe_allow_html=True)
