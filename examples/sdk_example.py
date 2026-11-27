"""Target scraper API: DataGuru Python SDK example.

Runs DataGuru's Target APIs and prints the JSON they return:
  - Target Product Details: $0.0022 per successful request ($2.20 per 1,000)
  - Target Product Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py target-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def target_product_details(dg):
    """Target Product Details: Get product details from a Target.com product URL, including price, ratings, specifications, images and availability."""
    return dg.call(
        "target-product-details",
        product_url="https://www.target.com/p/apple-airpods-5-wireless-earbuds-with-active-noise-cancellation-and-wireless-charging-case/-/A-85978619",
    )


def target_product_search(dg):
    """Target Product Search: Search Target.com by keyword and get matching products with titles, prices, ratings, review counts, images, and specifications."""
    return dg.call(
        "target-product-search",
        query="airpods",
    )


EXAMPLES = {
    "target-product-details": target_product_details,
    "target-product-search": target_product_search,
}
DEFAULT = ['target-product-details', 'target-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
