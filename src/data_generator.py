import json
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


def generate_shopify_orders(count=50, random_seed=None):
    """Return a DataFrame of mock Shopify order records."""
    if random_seed is not None:
        random.seed(random_seed)

    rows = []
    for i in range(1, count + 1):
        email = "puzaghimire@gmail.com" if i % 5 == 0 else f"user{i}@email.com"
        rows.append(
            {
                "order_id": f"SHP-{1000 + i}",
                "created_at": (datetime.now() - timedelta(days=random.randint(1, 30))).isoformat(),
                "customer_email": email,
                "checkout_payload": json.dumps(
                    {
                        "sku": f"SKU-{random.randint(10, 15)}",
                        "price": random.randint(20, 100),
                        "discount_code": "WELCOME10",
                    }
                ),
                "payment_status": "paid",
            }
        )
    return pd.DataFrame(rows)


def generate_legacy_pos_orders(count=50, random_seed=None):
    """Return a DataFrame of mock legacy POS sales records."""
    if random_seed is not None:
        random.seed(random_seed)

    rows = []
    for i in range(1, count + 1):
        phone = "425-444-0123" if i % 5 == 0 else f"555-01{i:02d}"
        rows.append(
            {
                "receipt_number": f"POS-99{i}",
                "transaction_date": (datetime.now() - timedelta(days=random.randint(1, 30))).strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "loyalty_phone": phone,
                "item_sku": f"SKU-{random.randint(10, 15)}",
                "amount": random.randint(20, 100),
                "store_id": "STORE_001",
            }
        )
    return pd.DataFrame(rows)


def write_csv(dataframe: pd.DataFrame, path):
    """Write a DataFrame to the given CSV path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    dataframe.to_csv(path, index=False)
    return path


def generate_mock_data(output_dir=".", count=50, random_seed=None):
    """Generate both Shopify and legacy POS mock datasets and save them as CSV files."""
    output_dir = Path(output_dir)
    shopify = generate_shopify_orders(count=count, random_seed=random_seed)
    pos = generate_legacy_pos_orders(count=count, random_seed=random_seed)

    shopify_path = output_dir / "shopify_orders.csv"
    legacy_path = output_dir / "legacy_pos_orders.csv"
    write_csv(shopify, shopify_path)
    write_csv(pos, legacy_path)
    return shopify_path, legacy_path


def parse_checkout_payload(payload_text):
    """Parse a checkout_payload JSON string into a Python dictionary."""
    return json.loads(payload_text)


if __name__ == "__main__":
    generate_mock_data()
    print("✅ Mock data generated: shopify_orders.csv and legacy_pos_orders.csv")
