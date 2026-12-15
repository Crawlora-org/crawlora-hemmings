# @crawlora-org/hemmings — Hemmings API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Hemmings API.
It exposes 25 API endpoints for collector vehicle classifieds, auctions, parts, price guides, dealers, and events through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-homepage). It does not run a browser or scrape Hemmings locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Hemmings or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-pricing)

## Install

```sh
npm install @crawlora-org/hemmings
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { HemmingsClient } from "@crawlora-org/hemmings";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new HemmingsClient({ apiKey });
const result1 = await client.catalog({});
console.log(result1);
const result2 = await client.priceGuideSelectors({});
console.log(result2);
```

The client also exports `Client` as an alias for `HemmingsClient`. Operation
methods are available directly in camelCase and through the `hemmings`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Hemmings API endpoints

This package exposes each route below as a direct method and through the `hemmings` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
