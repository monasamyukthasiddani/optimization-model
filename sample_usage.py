#!/usr/bin/env python3
"""
Sample usage script for the enhanced optimization system
This demonstrates how to use the ProductionOptimizer class programmatically
"""

from enhanced_optimization import ProductionOptimizer
import json

def demo_usage():
    """Demonstrate the optimizer with sample data"""
    optimizer = ProductionOptimizer()
    
    # Pre-populate with sample data instead of user input
    print("=== Demo Mode: Using Sample Data ===")
    
    # Sample products
    optimizer.products = [
        {'name': 'Widget A', 'profit': 50, 'cost': 30, 'variable': None},
        {'name': 'Widget B', 'profit': 70, 'cost': 45, 'variable': None},
        {'name': 'Widget C', 'profit': 60, 'cost': 35, 'variable': None}
    ]
    
    # Sample constraints
    optimizer.constraints = [
        {
            'name': 'Labor Hours',
            'max_available': 1000,
            'usage': {'Widget A': 2, 'Widget B': 3, 'Widget C': 2.5}
        },
        {
            'name': 'Raw Material',
            'max_available': 800,
            'usage': {'Widget A': 1.5, 'Widget B': 2, 'Widget C': 1.8}
        },
        {
            'name': 'Machine Time',
            'max_available': 600,
            'usage': {'Widget A': 1, 'Widget B': 1.5, 'Widget C': 1.2}
        }
    ]
    
    # Solve optimization
    results = optimizer.solve_optimization()
    
    # Display results
    print("\n=== Demo Results ===")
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
        
        # Create plots
        optimizer.plot_profit_analysis(results)
        
        # Perform sensitivity analysis
        sensitivity = optimizer.sensitivity_analysis()
        optimizer.plot_sensitivity_analysis(sensitivity)
        
        # Export results
        optimizer.export_results(results, 'demo_results.json')
        print("\nDemo completed! Check the generated plots and demo_results.json")

if __name__ == "__main__":
    demo_usage()
