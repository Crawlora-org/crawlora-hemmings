# crawlora-hemmings — Hemmings API client for Python

Python client for Crawlora's hosted Hemmings API. It exposes 25 API endpoints covering collector vehicle classifieds, auctions, parts, price guides, dealers, and events. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-homepage); the package does not run a browser or scrape
Hemmings locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Hemmings or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-pricing)

## Install

```sh
python -m pip install crawlora-hemmings
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_hemmings import HemmingsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with HemmingsClient(api_key=api_key) as client:
    result_1 = client.catalog()
    print(result_1)
    result_2 = client.price_guide_selectors()
    print(result_2)
```

The package also exports `Client` as an alias for `HemmingsClient`. Operation
methods are available directly in snake_case and through the `hemmings`
group. The async package client is `AsyncHemmingsClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_hemmings import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.catalog()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/examples/python.py) for a complete usage example.

## Supported Hemmings API endpoints

This package exposes every route below through direct snake_case methods and the `hemmings` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/hemmings/auctions/lookup` | `hemmings-auction` | Get a Hemmings auction lot overview |
| `GET` | `/hemmings/auctions/partners` | `hemmings-partner-auctions` | List upcoming Hemmings partner auctions |
| `GET` | `/hemmings/auctions/sold` | `hemmings-sold-auctions` | Get the Hemmings sold auctions snapshot |
| `GET` | `/hemmings/catalog` | `hemmings-catalog` | Discover Hemmings makes, models, and years |
| `GET` | `/hemmings/clubs` | `hemmings-clubs` | Search the Hemmings car club directory |
| `GET` | `/hemmings/clubs/lookup` | `hemmings-club` | Get a Hemmings car club |
| `GET` | `/hemmings/dealers` | `hemmings-dealers` | Browse the Hemmings dealer directory |
| `GET` | `/hemmings/dealers/by-location` | `hemmings-dealers-by-location` | Find Hemmings dealers by location |
| `GET` | `/hemmings/dealers/showroom` | `hemmings-dealer-showroom` | Read the Hemmings dealer showroom |
| `GET` | `/hemmings/events` | `hemmings-events` | List Hemmings calendar events |
| `GET` | `/hemmings/events/filters` | `hemmings-events-filters` | List Hemmings calendar filters |
| `GET` | `/hemmings/events/lookup` | `hemmings-event` | Get a Hemmings calendar event |
| `GET` | `/hemmings/listings/filters` | `hemmings-filters` | Get Hemmings classifieds filter values |
| `GET` | `/hemmings/listings/lookup` | `hemmings-listing` | Get a Hemmings vehicle listing |
| `GET` | `/hemmings/listings/search` | `hemmings-search` | Search Hemmings classifieds |
| `GET` | `/hemmings/listings/sold` | `hemmings-sold-classifieds` | Get the Hemmings sold classifieds snapshot |
| `GET` | `/hemmings/metros` | `hemmings-metros` | List Hemmings metro groups and city selectors |
| `GET` | `/hemmings/museums` | `hemmings-museums` | Search the Hemmings car museum directory |
| `GET` | `/hemmings/museums/filters` | `hemmings-museums-filters` | List Hemmings museum directory filters |
| `GET` | `/hemmings/museums/lookup` | `hemmings-museum` | Get a Hemmings car museum |
| `GET` | `/hemmings/parts/filters` | `hemmings-parts-filters` | Discover Hemmings parts search filters |
| `GET` | `/hemmings/parts/lookup` | `hemmings-part` | Look up a Hemmings parts listing |
| `GET` | `/hemmings/parts/search` | `hemmings-parts` | Search Hemmings collector parts |
| `GET` | `/hemmings/price-guide` | `hemmings-price-guide` | Get Hemmings historic asking prices |
| `GET` | `/hemmings/price-guide/selectors` | `hemmings-price-guide-selectors` | Discover Hemmings price guide makes and models |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
