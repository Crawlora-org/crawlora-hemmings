import os

from crawlora_hemmings import HemmingsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with HemmingsClient(api_key=api_key) as client:
    catalog = client.catalog()
    print('catalog', catalog)
    price_guide_selectors = client.price_guide_selectors()
    print('price_guide_selectors', price_guide_selectors)
