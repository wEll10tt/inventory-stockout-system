# AI-Driven Inventory Classification & Stockout Alert System

A command-line decision-support demo for retail inventory. It sorts products into ABC priority classes, applies rule-based (expert system) stockout alerts with class-specific thresholds, and shows the reasoning behind each recommendation step by step. Built in Python with scikit-learn.

**Course:** CSC510 Foundations of Artificial Intelligence, Colorado State University Global (February 2026)

---

## Contents

- [The problem](#the-problem)
- [How it works](#how-it-works)
- [AI concepts demonstrated](#ai-concepts-demonstrated)
- [Example session](#example-session)
- [How to run](#how-to-run)
- [Results on the sample catalog](#results-on-the-sample-catalog)
- [Limitations](#limitations)
- [Course work vs. portfolio additions](#course-work-vs-portfolio-additions)

## The problem

Large multi-category retailers carry thousands of products with different values and demand. Managers need to know which items deserve the most attention, and when an item is close enough to running out that it should be reordered. This project models that decision process for a small sample catalog and makes every recommendation explainable.

## How it works

1. **Product catalog.** Eight sample products across five categories (grocery, electronics, home goods, apparel, health/OTC), each with price, annual sales, current stock and monthly sales velocity.
2. **ABC classification.** Each product is labeled by annual sales:

   | Class | Annual sales | Low-stock threshold |
   |---|---|---|
   | A (high priority) | over $30,000 | below 10 units |
   | B | over $15,000 up to $30,000 | below 7 units |
   | C | $15,000 or less | below 5 units |

3. **Decision tree.** A scikit-learn `DecisionTreeClassifier` is trained on price, stock, sales velocity and annual sales to predict each product's class, and its prediction is shown in the analysis.
4. **Expert-system alerts.** Rules combine the product's class and stock level into one of five recommendations, from "Stock level is healthy" to "Critical low stock for high-priority (A) item! Expedite reorder" or "OUT OF STOCK".
5. **Reasoning steps.** Each analysis ends with the steps taken: check the class, check the stock, evaluate the risk, recommend an action.

## AI concepts demonstrated

| Concept | How it appears in the program |
|---|---|
| Machine learning classification | Decision tree predicts the ABC class from product attributes |
| Search | The decision tree searches the attribute space for the splits that separate the classes |
| Expert system | Transparent if-then business rules generate stock alerts |
| Knowledge representation | Products stored as structured records (Python dictionaries); business rules encoded as functions |
| Symbolic planning | Each decision is broken into an ordered sequence of reasoning steps shown to the user |

Deep learning was deliberately not used: the task is small and needs to be explainable, which suits a decision tree and rule-based logic.

## Example session

```text
Select a product by number (or type 'exit' to quit): 2

--- Product Analysis ---
Name: LED TV
Category: Electronics
Price: $399.99
Annual Sales: $70000
Sales Velocity: 15 units/mo
Current Stock: 6 units
Predicted Class (ABC): A

ALERT: Warning: Critical low stock for high-priority (A) item! Expedite reorder.

Symbolic Planning Steps:
 - Check product class: A
 - Check current stock: 6
 - Evaluate risk and determine recommended action:
 - Warning: Critical low stock for high-priority (A) item! Expedite reorder.
```

## How to run

Requires Python 3 and scikit-learn. No data files or internet connection needed.

```bash
pip install -r requirements.txt
python inventory_system.py
```

Pick a product by number to analyze it, press Enter to return to the list, and type `exit` to quit.

## Results on the sample catalog

Output of the final code (re-run December 2026):

| Product | Category | Class | Stock | Alert |
|---|---|---|---|---|
| LED TV | Electronics | A | 6 | Critical low stock: expedite reorder |
| Organic Milk | Grocery | A | 25 | Healthy |
| Ibuprofen | Health/OTC | A | 18 | Healthy |
| Bananas | Grocery | A | 65 | Healthy |
| Laundry Detergent | Home Goods | B | 40 | Healthy |
| Winter Jacket | Apparel | B | 10 | Healthy |
| Bluetooth Headphones | Electronics | C | 12 | Healthy |
| Running Shoes | Apparel | C | 8 | Healthy |

The decision tree's predicted class matches the rule-based class for all eight products.

## Limitations

This is a concept demonstration, not a production forecasting tool.

- **The decision tree reproduces the rule rather than learning something new.** It is trained and evaluated on the same eight products, and its labels come straight from one of its inputs (annual sales), so it matches the ABC thresholds by construction. The code marks it "for demonstration only".
- **Alerts use the rule-based class.** The tree's prediction is displayed, but the stock alerts are driven by the threshold label.
- **Hardcoded sample data.** No connection to a real inventory system or live sales feed; "real-time" here means interactive.
- **Boundary wording.** A code comment describes class B as "$15,000–$30,000", but the rule requires sales *above* $15,000, so a product at exactly $15,000 (Bluetooth Headphones) is class C.
- **No demand forecasting.** Sales velocity is shown but not used to project when stock will run out.

Natural next steps: a larger, realistic dataset with a held-out test set, reorder points based on sales velocity and supplier lead time, and a demand-forecasting model.

## Course work vs. portfolio additions

- **Original course work (February 2026):** the program (`inventory_system.py`, renamed from the submitted file; code unchanged) and the design and AI-concepts analysis summarized above, from the course paper.
- **Added for this portfolio (December 2026):** this README, the example session and results table from a re-run, `requirements.txt`, `.gitignore` and `LICENSE`.

## Author

Whitney Elliott
