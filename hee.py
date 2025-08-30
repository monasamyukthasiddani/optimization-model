

from pulp import *

# Step 2: Create a Linear Programming Problem
model = LpProblem("Maximize_Profit", LpMaximize)

# Step 3: Define Decision Variables
# x = number of Chairs, y = number of Tables
x = LpVariable("Chairs", lowBound=0, cat='Integer')
y = LpVariable("Tables", lowBound=0, cat='Integer')

# Step 4: Define the Objective Function (Maximize Profit)
model += 50 * x + 80 * y, "Total_Profit"

# Step 5: Add Constraints
model += 2 * x + 4 * y <= 100, "Labor_Hours_Constraint"
model += 3 * x + 2 * y <= 90, "Wood_Units_Constraint"

# Step 6: Solve the Problem
model.solve()

# Step 7: Display the Results
print("📊 Optimization Result:")
print("Status:", LpStatus[model.status])
print("Number of Chairs to produce:", int(x.varValue))
print("Number of Tables to produce:", int(y.varValue))
print("Maximum Profit: ₹", value(model.objective))
