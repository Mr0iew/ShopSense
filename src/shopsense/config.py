from pathlib import Path

# config.py -> shopsense -> src -> ShopSense
ROOT = Path(__file__).resolve().parents[2]

RAW = ROOT / "raw"
PROCESSED = ROOT / "processed"

PATHS = {
    "order_items": RAW / "order_items.csv",
    "orders_2024": RAW / "orders_2024.csv",
    "orders_2025": RAW / "orders_2025.csv",
    "store_master": RAW / "store_master.xlsx",
    "orders_all": PROCESSED / "orders.csv",
}