# Enhanced Production Optimization System

This enhanced system provides comprehensive production optimization with user inputs, profit maximization, production cost calculation, and interactive graph plotting.

## Features

- **Interactive User Input**: Dynamic input for products, profits, costs, and constraints
- **Profit Maximization**: Advanced linear programming using PuLP
- **Production Cost Calculation**: Detailed cost analysis for each product
- **Interactive Graphs**: Multiple visualization types including:
  - Profit analysis by product
  - Production quantities
  - Resource utilization
  - Sensitivity analysis
- **Export Results**: Save optimization results to JSON
- **Sensitivity Analysis**: Analyze how profit changes affect outcomes

## Files

- `enhanced_optimization.py`: Main optimization system
- `sample_usage.py`: Demo script with sample data
- `requirements.txt`: Required dependencies
- `README.md`: This documentation

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode
```bash
python enhanced_optimization.py
```

### Demo Mode (with sample data)
```bash
python sample_usage.py
```

## System Flow

1. **Input Collection**: System collects product details, profits, costs, and resource constraints
2. **Optimization**: Linear programming solver finds optimal production quantities
3. **Analysis**: Calculates maximum profit, production costs, and revenue
4. **Visualization**: Generates comprehensive plots and charts
5. **Export**: Saves results to JSON file

## Graph Types Generated

1. **Profit Analysis Bar Chart**: Shows profit, cost, and revenue by product
2. **Production Quantities**: Optimal quantities for each product
3. **Resource Utilization**: How much of each resource is used
4. **Sensitivity Analysis**: Impact of profit changes on total profit
5. **Profit Margin Pie Chart**: Distribution of profit margins

## Example Output

```
=== Optimization Results ===
Status: Optimal

Product Details:
Widget A:
  Quantity to produce: 125.50 units
  Production cost: $376
