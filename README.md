# Hemmings clients for Crawlora

Official Crawlora client packages for the hosted Hemmings API. Access 25 API endpoints covering collector vehicle classifieds, auctions, parts, price guides, dealers, and events from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Hemmings locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Hemmings or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/hemmings`](javascript/README.md)
- Python: [`crawlora-hemmings`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-hemmings`](go.mod)
- Ruby: [`crawlora-hemmings`](ruby/README.md)
- Java: [`net.crawlora:crawlora-hemmings:0.1.0`](java/README.md)
- PHP: [`crawlora/hemmings`](php/README.md)
- Rust: [`crawlora-hemmings`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 25 selected public Hemmings API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
