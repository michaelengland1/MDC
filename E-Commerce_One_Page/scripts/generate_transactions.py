import argparse
import csv
import json
import os
import random
from datetime import datetime, timedelta

parser = argparse.ArgumentParser(description="Generate synthetic e-commerce transactions from a product config.")
parser.add_argument(
    "--config",
    default=os.path.join(os.path.dirname(__file__), "..", "config", "products.template.json"),
    help="Path to a products config JSON (base template or a prospect copy under config/prospects/).",
)
parser.add_argument(
    "--output",
    default=os.path.join(os.path.dirname(__file__), "..", "data", "transactions_500.csv"),
    help="Path to write the generated CSV.",
)
args = parser.parse_args()

with open(args.config, encoding="utf-8") as f:
    product_config = json.load(f)

currency = product_config.get("currency", "USD")

random.seed(42)

first_names = [
    "Ava", "Liam", "Noah", "Olivia", "Emma", "Sophia", "Jackson", "Mason", "Ethan", "Isabella",
    "Mia", "James", "Benjamin", "Lucas", "Henry", "Charlotte", "Amelia", "Harper", "Elijah", "Aiden",
    "Logan", "Caleb", "Daniel", "Matthew", "Leo", "Ella", "Grace", "Chloe", "Nora", "Lily",
    "Hannah", "Zoe", "Stella", "Lucy", "Ruby", "Sofia", "Mila", "Luna", "Paisley", "Aurora"
]

last_names = [
    "Smith", "Johnson", "Brown", "Davis", "Miller", "Wilson", "Moore", "Taylor", "Anderson", "Thomas",
    "Jackson", "White", "Harris", "Martin", "Thompson", "Garcia", "Martinez", "Robinson", "Clark", "Rodriguez",
    "Lewis", "Lee", "Walker", "Hall", "Allen", "Young", "King", "Wright", "Scott", "Green"
]

states = {
    "CA": {"city": "Los Angeles", "zip": "90001"},
    "TX": {"city": "Houston", "zip": "77001"},
    "FL": {"city": "Miami", "zip": "33101"},
    "NY": {"city": "New York", "zip": "10001"},
    "IL": {"city": "Chicago", "zip": "60601"},
    "WA": {"city": "Seattle", "zip": "98101"},
    "AZ": {"city": "Phoenix", "zip": "85001"},
    "CO": {"city": "Denver", "zip": "80201"},
    "GA": {"city": "Atlanta", "zip": "30301"},
    "MA": {"city": "Boston", "zip": "02108"},
    "PA": {"city": "Philadelphia", "zip": "19101"},
    "NC": {"city": "Charlotte", "zip": "28202"},
    "VA": {"city": "Richmond", "zip": "23218"},
    "OH": {"city": "Columbus", "zip": "43215"},
    "MI": {"city": "Detroit", "zip": "48201"},
}

products = [
    (p["id"], p["name"], p["category"], p["subcategory"], p["sku"], p["price"])
    for p in product_config["products"]
]

payment_methods = ["Credit Card", "PayPal", "Apple Pay", "Shop Pay"]
fulfillment_statuses = ["Delivered", "In Transit", "Processing", "Pending"]
shipping_providers = ["UPS", "FedEx", "USPS", "DHL"]
channels = ["Online Store", "Instagram", "Facebook", "Google Ads", "Email", "TikTok", "Direct"]
campaign_sources = ["Organic", "Paid Social", "Search", "Email Campaign", "Affiliate", "Referral"]

customers = []
for i in range(1, 201):
    first = random.choice(first_names)
    last = random.choice(last_names)
    state = random.choice(list(states.keys()))
    city = states[state]["city"]
    zip_code = f"{random.randint(10000, 99999)}"
    email = f"{first.lower()}.{last.lower()}{i}@example.com"
    customer_id = f"C{i:03d}"
    customers.append({
        "Customer_ID": customer_id,
        "Customer_Name": f"{first} {last}",
        "Email": email,
        "City": city,
        "State": state,
        "Zip_Code": zip_code,
        "Country": "United States"
    })

rows = []
customer_order_counts = {}

for i in range(1, 501):
    customer = random.choice(customers)
    product_id, product_name, category, subcategory, sku, base_price = random.choice(products)
    qty = random.randint(1, 3)
    unit_price = round(base_price * random.uniform(0.95, 1.10), 2)
    subtotal = round(unit_price * qty, 2)

    discount = 0.0
    if random.random() < 0.35:
        discount = round(subtotal * random.uniform(0.05, 0.2), 2)

    shipping = round(random.choice([0.0, 4.99, 7.99, 12.99]), 2)
    tax = round((subtotal - discount) * 0.08, 2)
    order_total = round(subtotal - discount + shipping + tax, 2)

    is_returned = random.random() < 0.08
    refund_amount = round(order_total * random.uniform(0.15, 0.6), 2) if is_returned else 0.0
    net_sales = round(order_total - refund_amount, 2)

    customer_id = customer["Customer_ID"]
    customer_order_counts[customer_id] = customer_order_counts.get(customer_id, 0) + 1
    is_first_order = customer_order_counts[customer_id] == 1

    order_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 548))
    order_hour = random.randint(8, 21)
    day_name = order_date.strftime("%A")
    week_num = order_date.isocalendar().week

    row = {
        "Order_ID": f"ORD-{i:05d}",
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Order_Month": order_date.strftime("%B"),
        "Order_Quarter": (order_date.month - 1) // 3 + 1,
        "Order_Year": order_date.year,
        "Customer_ID": customer_id,
        "Customer_Name": customer["Customer_Name"],
        "Email": customer["Email"],
        "City": customer["City"],
        "State": customer["State"],
        "Zip_Code": customer["Zip_Code"],
        "Country": customer["Country"],
        "Product_ID": product_id,
        "Product_Name": product_name,
        "Product_Category": category,
        "Product_Subcategory": subcategory,
        "SKU": sku,
        "Quantity": qty,
        "Unit_Price": unit_price,
        "Discount_Amount": discount,
        "Shipping_Amount": shipping,
        "Tax_Amount": tax,
        "Order_Total": order_total,
        "Refund_Amount": refund_amount,
        "Net_Sales": net_sales,
        "Payment_Method": random.choice(payment_methods),
        "Fulfillment_Status": random.choice(fulfillment_statuses),
        "Shipping_Provider": random.choice(shipping_providers),
        "Channel": random.choice(channels),
        "Campaign_Source": random.choice(campaign_sources),
        "Currency": currency,
        "Is_Returned": is_returned,
        "Is_First_Order": is_first_order,
        "Order_Hour": order_hour,
        "Order_Day_Name": day_name,
        "Order_Week": week_num,
    }
    rows.append(row)

output_path = args.output
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows and saved to {output_path}")
