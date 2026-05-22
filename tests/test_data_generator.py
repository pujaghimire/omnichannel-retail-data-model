import json
import runpy
from datetime import datetime
from pathlib import Path

import pandas as pd

from src import data_generator


def test_generate_shopify_orders_returns_dataframe():
    df = data_generator.generate_shopify_orders(count=10, random_seed=123)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 10
    assert list(df.columns) == [
        "order_id",
        "created_at",
        "customer_email",
        "checkout_payload",
        "payment_status",
    ]
    assert df["order_id"].iloc[0].startswith("SHP-")
    assert df["payment_status"].unique().tolist() == ["paid"]

    payload = json.loads(df.loc[0, "checkout_payload"])
    assert payload["discount_code"] == "WELCOME10"
    assert payload["sku"].startswith("SKU-")
    assert isinstance(payload["price"], int)

    created_at = datetime.fromisoformat(df.loc[0, "created_at"])
    assert created_at.year >= 2020


def test_generate_legacy_pos_orders_returns_dataframe():
    df = data_generator.generate_legacy_pos_orders(count=10, random_seed=123)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 10
    assert list(df.columns) == [
        "receipt_number",
        "transaction_date",
        "loyalty_phone",
        "item_sku",
        "amount",
        "store_id",
    ]
    assert df["receipt_number"].iloc[0].startswith("POS-99")
    assert df["store_id"].unique().tolist() == ["STORE_001"]

    parsed = datetime.strptime(df.loc[0, "transaction_date"], "%Y-%m-%d %H:%M:%S")
    assert parsed.year >= 2020


def test_write_csv_and_generate_mock_data(tmp_path):
    output_dir = tmp_path / "generated"
    shopify_path, legacy_path = data_generator.generate_mock_data(
        output_dir=output_dir, count=5, random_seed=42
    )

    assert shopify_path.exists()
    assert legacy_path.exists()

    shopify_df = pd.read_csv(shopify_path)
    legacy_df = pd.read_csv(legacy_path)

    assert len(shopify_df) == 5
    assert len(legacy_df) == 5
    assert "checkout_payload" in shopify_df.columns
    assert "transaction_date" in legacy_df.columns
    assert shopify_df["customer_email"].iloc[0].endswith("@email.com")


def test_parse_checkout_payload_returns_dict():
    sample_json = '{"sku": "SKU-10", "price": 55, "discount_code": "WELCOME10"}'
    payload = data_generator.parse_checkout_payload(sample_json)

    assert payload["sku"] == "SKU-10"
    assert payload["price"] == 55
    assert payload["discount_code"] == "WELCOME10"


def test_data_generator_main_executes(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    runpy.run_path(data_generator.__file__, run_name="__main__")

    assert (tmp_path / "shopify_orders.csv").exists()
    assert (tmp_path / "legacy_pos_orders.csv").exists()
