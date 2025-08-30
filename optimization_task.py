import pulp

# Define the problem
prob = pulp.LpProblem("Maximize_Profit", pulp.LpMaximize)

# Decision variables
x = pulp.LpVariable('x', lowBound=0, cat='Continuous')  
y = pulp.LpVariable('y', lowBound=0, cat='Continuous')  

# Objective function
prob += 600 * x + 700 * y, "Total Profit"

# Constraints
prob += 2 * x + y <= 500, "Material Constraint"
prob += x + 2 * y <= 450, "Labor Constraint"

# Add a constraint to fix x to a specific value
prob += x == 50, "Fix Product 234"

# Solve the problem
prob.solve()

# Results
print(f"Status: {pulp.LpStatus[prob.status]}")
print(f"Produce {x.varValue} units of Product 234")
print(f"Produce {y.varValue} units of Product 435")
print(f"Maximum Profit: ${pulp.value(prob.objective)}")