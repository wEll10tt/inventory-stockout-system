"""
Author: Whitney Elliott
Date: February 1, 2026
Project: AI-Driven Inventory Classficiation and Stockout Alert System
Course: Foundations of Artificial Intelligence


AI-Driven Inventory Classification & Stockout Alert System
=========================================================
This program simulates a retail inventory decision-support tool
(like one for Walmart or similar stores). It classifies products 
using ABC analysis (based on sales value), detects stockout risk,
and provides rule-based (expert system) alerts to the user.

- Classification: DecisionTreeClassifier (scikit-learn)
- Expert System: Rule-based alerting for stockout risk
- Knowledge Representation: Python dicts/classes
- Symbolic Planning: Sequence of logical actions (check class, stock, recommend)
- CLI interaction: User can repeatedly select and analyze products

"""

import sys
from sklearn.tree import DecisionTreeClassifier

# 1. Define the inventory as a list of dicts (simulate Walmart's diversity)
products = [
    {"name": "Organic Milk", "category": "Grocery", "price": 4.50, "annual_sales": 32000, "stock": 25, "sales_velocity": 350},
    {"name": "LED TV", "category": "Electronics", "price": 399.99, "annual_sales": 70000, "stock": 6, "sales_velocity": 15},
    {"name": "Laundry Detergent", "category": "Home Goods", "price": 8.99, "annual_sales": 21000, "stock": 40, "sales_velocity": 100},
    {"name": "Winter Jacket", "category": "Apparel", "price": 89.99, "annual_sales": 18000, "stock": 10, "sales_velocity": 30},
    {"name": "Ibuprofen", "category": "Health/OTC", "price": 6.99, "annual_sales": 40000, "stock": 18, "sales_velocity": 250},
    {"name": "Bluetooth Headphones", "category": "Electronics", "price": 59.99, "annual_sales": 15000, "stock": 12, "sales_velocity": 25},
    {"name": "Bananas", "category": "Grocery", "price": 0.59, "annual_sales": 50000, "stock": 65, "sales_velocity": 900},
    {"name": "Running Shoes", "category": "Apparel", "price": 75.00, "annual_sales": 12000, "stock": 8, "sales_velocity": 20}
]

# 2. ABC Classification thresholds (based on annual sales)
#    A: >$30,000   B: $15,000-$30,000   C: <$15,000
def label_abc(annual_sales):
    if annual_sales > 30000:
        return 'A'
    elif annual_sales > 15000:
        return 'B'
    else:
        return 'C'

# Add 'class' to each product for reference (for display and ML training)
for product in products:
    product['class'] = label_abc(product['annual_sales'])

# 3. Prepare data for Decision Tree Classifier (for demonstration only)
# Features: price, stock, sales_velocity, annual_sales
X = [[p["price"], p["stock"], p["sales_velocity"], p["annual_sales"]] for p in products]
y = [p["class"] for p in products]
clf = DecisionTreeClassifier()
clf.fit(X, y)

# 4. Rule-based expert system: generate stock alert based on class and stock
def stockout_alert(product):
    # Lower thresholds for higher-value products (A-class are critical)
    thresholds = {'A': 10, 'B': 7, 'C': 5}
    low_stock_threshold = thresholds.get(product['class'], 7)
    if product["stock"] <= 0:
        return "!! OUT OF STOCK: Immediate reorder required !!"
    elif product["stock"] < low_stock_threshold:
        if product['class'] == 'A':
            return "Warning: Critical low stock for high-priority (A) item! Expedite reorder."
        elif product['class'] == 'B':
            return "Notice: Stock is low for B-class item. Schedule reorder soon."
        else:
            return "Stock is low for C-class item. Consider bulk reorder at next restock."
    else:
        return "Stock level is healthy. No action needed."

# 5. Symbolic planning: display logical sequence of reasoning
def symbolic_plan(product):
    plan_steps = [
        f"Check product class: {product['class']}",
        f"Check current stock: {product['stock']}",
        "Evaluate risk and determine recommended action:"
    ]
    plan_steps.append(stockout_alert(product))
    return plan_steps

# 6. Main CLI loop for user interaction
def print_inventory():
    print("\nAvailable Products:")
    for idx, prod in enumerate(products):
        print(f"{idx+1}: {prod['name']} (Category: {prod['category']}, Stock: {prod['stock']})")

def analyze_product(product):
    print("\n--- Product Analysis ---")
    print(f"Name: {product['name']}")
    print(f"Category: {product['category']}")
    print(f"Price: ${product['price']:.2f}")
    print(f"Annual Sales: ${product['annual_sales']}")
    print(f"Sales Velocity: {product['sales_velocity']} units/mo")
    print(f"Current Stock: {product['stock']} units")

    # Predict class using DecisionTree (for demo, matches label_abc for now)
    features = [[product["price"], product["stock"], product["sales_velocity"], product["annual_sales"]]]
    pred_class = clf.predict(features)[0]
    print(f"Predicted Class (ABC): {pred_class}")

    # Show rule-based alert
    alert = stockout_alert(product)
    print(f"\nALERT: {alert}")

    # Show symbolic planning
    print("\nSymbolic Planning Steps:")
    for step in symbolic_plan(product):
        print(f" - {step}")

def main():
    print("Welcome to the AI-Driven Inventory Classification & Stockout Alert System!")
    while True:
        print_inventory()
        choice = input("\nSelect a product by number (or type 'exit' to quit): ").strip()
        if choice.lower() == 'exit':
            print("Goodbye!")
            sys.exit()
        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(products):
            print("Invalid choice, try again.")
            continue
        idx = int(choice) - 1
        analyze_product(products[idx])
        input("\nPress Enter to continue...\n")

if __name__ == "__main__":
    main()

