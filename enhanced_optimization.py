import pulp
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from typing import List, Dict, Tuple
import json

class ProductionOptimizer:
    def __init__(self):
        self.products = []
        self.constraints = []
        self.problem = None
        
    def get_user_inputs(self):
        """Get user inputs for products and constraints"""
        print("=== Production Optimization System ===\n")
        
        # Get number of products
        while True:
            try:
                num_products = int(input("Enter number of product types: "))
                if num_products <= 0:
                    print("Please enter a positive number.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")
        
        # Get product details
        for i in range(num_products):
            print(f"\n--- Product {i+1} ---")
            name = input(f"Enter product {i+1} name: ").strip()
            
            while True:
                try:
                    profit = float(input(f"Enter profit per unit for {name}: $"))
                    if profit < 0:
                        print("Profit cannot be negative.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid number.")
            
            while True:
                try:
                    cost = float(input(f"Enter production cost per unit for {name}: $"))
                    if cost < 0:
                        print("Cost cannot be negative.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid number.")
            
            self.products.append({
                'name': name,
                'profit': profit,
                'cost': cost,
                'variable': None
            })
        
        # Get constraints
        print("\n=== Resource Constraints ===")
        while True:
            try:
                num_constraints = int(input("Enter number of resource constraints: "))
                if num_constraints <= 0:
                    print("Please enter a positive number.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")
        
        for i in range(num_constraints):
            print(f"\n--- Constraint {i+1} ---")
            constraint_name = input(f"Enter constraint {i+1} name (e.g., Labor Hours, Material): ").strip()
            
            while True:
                try:
                    max_available = float(input(f"Enter maximum available {constraint_name}: "))
                    if max_available <= 0:
                        print("Please enter a positive number.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid number.")
            
            # Get resource usage for each product
            usage = {}
            for product in self.products:
                while True:
                    try:
                        usage_per_unit = float(input(f"Enter {constraint_name} usage per unit of {product['name']}: "))
                        if usage_per_unit < 0:
                            print("Usage cannot be negative.")
                            continue
                        usage[product['name']] = usage_per_unit
                        break
                    except ValueError:
                        print("Please enter a valid number.")
            
            self.constraints.append({
                'name': constraint_name,
                'max_available': max_available,
                'usage': usage
            })
    
    def solve_optimization(self) -> Dict:
        """Solve the linear programming problem"""
        if not self.products:
            raise ValueError("No products defined")
        
        # Create problem
        self.problem = pulp.LpProblem("Maximize_Profit", pulp.LpMaximize)
        
        # Create variables
        for product in self.products:
            product['variable'] = pulp.LpVariable(
                product['name'], 
                lowBound=0, 
                cat='Continuous'
            )
        
        # Objective function: Maximize profit
        self.problem += pulp.lpSum([
            product['profit'] * product['variable'] 
            for product in self.products
        ]), "Total_Profit"
        
        # Add constraints
        for constraint in self.constraints:
            self.problem += pulp.lpSum([
                constraint['usage'][product['name']] * product['variable']
                for product in self.products
            ]) <= constraint['max_available'], constraint['name']
        
        # Solve
        self.problem.solve()
        
        # Extract results
        results = {
            'status': pulp.LpStatus[self.problem.status],
            'products': {},
            'total_profit': 0,
            'total_cost': 0,
            'total_revenue': 0
        }
        
        if self.problem.status == pulp.LpStatusOptimal:
            for product in self.products:
                quantity = product['variable'].varValue
                profit = product['profit'] * quantity
                cost = product['cost'] * quantity
                revenue = profit + cost
                
                results['products'][product['name']] = {
                    'quantity': quantity,
                    'profit': profit,
                    'cost': cost,
                    'revenue': revenue
                }
                
                results['total_profit'] += profit
                results['total_cost'] += cost
                results['total_revenue'] += revenue
        
        return results
    
    def plot_profit_analysis(self, results: Dict):
        """Create comprehensive profit analysis plots"""
        if results['status'] != 'Optimal':
            print("Cannot plot - optimization failed")
            return
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Production Optimization Analysis', fontsize=16, fontweight='bold')
        
        # 1. Profit by Product
        products = list(results['products'].keys())
        profits = [results['products'][p]['profit'] for p in products]
        costs = [results['products'][p]['cost'] for p in products]
        revenues = [results['products'][p]['revenue'] for p in products]
        
        x = np.arange(len(products))
        width = 0.25
        
        ax1.bar(x - width, profits, width, label='Profit', color='green', alpha=0.7)
        ax1.bar(x, costs, width, label='Cost', color='red', alpha=0.7)
        ax1.bar(x + width, revenues, width, label='Revenue', color='blue', alpha=0.7)
        
        ax1.set_xlabel('Products')
        ax1.set_ylabel('Amount ($)')
        ax1.set_title('Profit, Cost, and Revenue by Product')
        ax1.set_xticks(x)
        ax1.set_xticklabels(products, rotation=45)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Production Quantities
        quantities = [results['products'][p]['quantity'] for p in products]
        colors = plt.cm.Set3(np.linspace(0, 1, len(products)))
        
        ax2.bar(products, quantities, color=colors, alpha=0.7)
        ax2.set_xlabel('Products')
        ax2.set_ylabel('Quantity to Produce')
        ax2.set_title('Optimal Production Quantities')
        ax2.set_xticklabels(products, rotation=45)
        ax2.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for i, v in enumerate(quantities):
            ax2.text(i, v + max(quantities)*0.01, f'{v:.1f}', ha='center', va='bottom')
        
        # 3. Resource Utilization
        constraint_names = [c['name'] for c in self.constraints]
        utilization = []
        
        for constraint in self.constraints:
            used = sum([
                constraint['usage'][product['name']] * results['products'][product['name']]['quantity']
                for product in self.products
            ])
            utilization.append((used / constraint['max_available']) * 100)
        
        ax3.barh(constraint_names, utilization, color='orange', alpha=0.7)
        ax3.set_xlabel('Utilization (%)')
        ax3.set_title('Resource Utilization')
        ax3.grid(True, alpha=0.3)
        
        # Add percentage labels
        for i, v in enumerate(utilization):
            ax3.text(v + 1, i, f'{v:.1f}%', va='center')
        
        # 4. Profit Margin Analysis
        profit_margins = [
            (results['products'][p]['profit'] / results['products'][p]['revenue']) * 100 
            if results['products'][p]['revenue'] > 0 else 0
            for p in products
        ]
        
        ax4.pie(profit_margins, labels=products, autopct='%1.1f%%', colors=colors)
        ax4.set_title('Profit Margin Distribution')
        
        plt.tight_layout()
        plt.show()
    
    def sensitivity_analysis(self) -> Dict:
        """Perform sensitivity analysis for profit changes"""
        if not self.problem or self.problem.status != pulp.LpStatusOptimal:
            print("Cannot perform sensitivity analysis - optimization failed")
            return {}
        
        base_results = self.solve_optimization()
        if base_results['status'] != 'Optimal':
            return {}
        
        sensitivity = {
            'base_profit': base_results['total_profit'],
            'product_sensitivity': {}
        }
        
        # Test profit changes for each product
        for product in self.products:
            original_profit = product['profit']
            variations = [-20, -10, 0, 10, 20]  # Percentage changes
            
            profits = []
            for variation in variations:
                # Temporarily change profit
                product['profit'] = original_profit * (1 + variation/100)
                
                # Solve with new profit
                temp_results = self.solve_optimization()
                if temp_results['status'] == 'Optimal':
                    profits.append(temp_results['total_profit'])
                else:
                    profits.append(0)
                
                # Restore original profit
                product['profit'] = original_profit
            
            sensitivity['product_sensitivity'][product['name']] = {
                'variations': variations,
                'profits': profits
            }
        
        return sensitivity
    
    def plot_sensitivity_analysis(self, sensitivity: Dict):
        """Plot sensitivity analysis results"""
        if not sensitivity:
            return
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        for product_name, data in sensitivity['product_sensitivity'].items():
            ax.plot(data['variations'], data['profits'], 
                   marker='o', label=product_name, linewidth=2)
        
        ax.set_xlabel('Profit Change (%)')
        ax.set_ylabel('Total Profit ($)')
        ax.set_title('Sensitivity Analysis: Profit vs Product Price Changes')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.axhline(y=sensitivity['base_profit'], color='r', 
                  linestyle='--', label='Base Profit')
        
        plt.tight_layout()
        plt.show()
    
    def export_results(self, results: Dict, filename: str = 'optimization_results.json'):
        """Export results to JSON file"""
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        print(f"Results exported to {filename}")

def main():
    """Main execution function"""
    optimizer = ProductionOptimizer()
    
    # Get user inputs
    optimizer.get_user_inputs()
    
    # Solve optimization
    print("\n=== Solving Optimization Problem ===")
    results = optimizer.solve_optimization()
    
    # Display results
    print("\n=== Optimization Results ===")
    print(f"Status: {results['status']}")
    
    if results['status'] == 'Optimal':
        print("\nProduct Details:")
        for product_name, data in results['products'].items():
            print(f"\n{product_name}:")
            print(f"  Quantity to produce: {data['quantity']:.2f} units")
            print(f"  Production cost: ${data['cost']:.2f}")
            print(f"  Revenue: ${data['revenue']:.2f}")
            print(f"  Profit: ${data['profit']:.2f}")
        
        print(f"\nTotal Production Cost: ${results['total_cost']:.2f}")
        print(f"Total Revenue: ${results['total_revenue']:.2f}")
        print(f"Maximum Profit: ${results['total_profit']:.2f}")
        
        # Plot analysis
        print("\n=== Generating Analysis Plots ===")
        optimizer.plot_profit_analysis(results)
        
        # Sensitivity analysis
        print("\n=== Performing Sensitivity Analysis ===")
        sensitivity = optimizer.sensitivity_analysis()
        optimizer.plot_sensitivity_analysis(sensitivity)
        
        # Export results
        optimizer.export_results(results)
    else:
        print("Optimization failed. Please check your inputs.")

if __name__ == "__main__":
    main()
