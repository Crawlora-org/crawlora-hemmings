# Hemmings API endpoint reference and client usage

This reference lists all 25 public Hemmings API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/hemmings`, `crawlora-hemmings`, and `crawlora-hemmings` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Hemmings locally; Crawlora is independent from and not endorsed by Hemmings or its owners.

The package tracks the public API contract revision `sha256:f8363baae1e47930a803eb64303c4173ab16a733c7f131c0a7f22e42b7cc0c1f` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `hemmings`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `auction` | `auction` | `hemmings.auction` | `GET /hemmings/auctions/lookup` | `auction` (query, required), `state` (query, optional; values: `sold`) | Get a Hemmings auction lot overview |
| `catalog` | `catalog` | `hemmings.catalog` | `GET /hemmings/catalog` | `make` (query, optional), `model` (query, optional) | Discover Hemmings makes, models, and years |
| `club` | `club` | `hemmings.club` | `GET /hemmings/clubs/lookup` | `club_id` (query, required) | Get a Hemmings car club |
| `clubs` | `clubs` | `hemmings.clubs` | `GET /hemmings/clubs` | `make` (query, optional), `model` (query, optional), `state` (query, optional), `club_name` (query, optional), `order_by` (query, optional; values: `clubname`, `city`), `page` (query, optional) | Search the Hemmings car club directory |
| `dealers` | `dealers` | `hemmings.dealers` | `GET /hemmings/dealers` | `page` (query, optional), `order_by` (query, optional; values: `title__asc`, `title__desc`, `inventory_count__desc`, `inventory_count__asc`) | Browse the Hemmings dealer directory |
| `dealersByLocation` | `dealers_by_location` | `hemmings.dealers_by_location` | `GET /hemmings/dealers/by-location` | `location` (query, required) | Find Hemmings dealers by location |
| `dealerShowroom` | `dealer_showroom` | `hemmings.dealer_showroom` | `GET /hemmings/dealers/showroom` | — | Read the Hemmings dealer showroom |
| `event` | `event` | `hemmings.event` | `GET /hemmings/events/lookup` | `listing_id` (query, required) | Get a Hemmings calendar event |
| `events` | `events` | `hemmings.events` | `GET /hemmings/events` | `start_date` (query, optional), `end_date` (query, optional), `category` (query, optional; values: `auction`, `car show`, `convention`, `flea market`, `other`, `swap meet`, `toy show`, `truck show`), `state` (query, optional), `region` (query, optional; values: `Mid-Atlantic`, `Midwest`, `New England`, `South`, `Southwest`, `West`), `sort` (query, optional; values: `date`, `state`), `page` (query, optional) | List Hemmings calendar events |
| `eventsFilters` | `events_filters` | `hemmings.events_filters` | `GET /hemmings/events/filters` | `start_date` (query, optional), `end_date` (query, optional), `category` (query, optional; values: `auction`, `car show`, `convention`, `flea market`, `other`, `swap meet`, `toy show`, `truck show`), `state` (query, optional), `region` (query, optional; values: `Mid-Atlantic`, `Midwest`, `New England`, `South`, `Southwest`, `West`) | List Hemmings calendar filters |
| `filters` | `filters` | `hemmings.filters` | `GET /hemmings/listings/filters` | `metro` (query, optional), `browse_category` (query, optional), `dealer` (query, optional), `make` (query, optional), `model` (query, optional) | Get Hemmings classifieds filter values |
| `listing` | `listing` | `hemmings.listing` | `GET /hemmings/listings/lookup` | `listing` (query, required) | Get a Hemmings vehicle listing |
| `metros` | `metros` | `hemmings.metros` | `GET /hemmings/metros` | — | List Hemmings metro groups and city selectors |
| `museum` | `museum` | `hemmings.museum` | `GET /hemmings/museums/lookup` | `museum_id` (query, required) | Get a Hemmings car museum |
| `museums` | `museums` | `hemmings.museums` | `GET /hemmings/museums` | `keyword` (query, optional), `name` (query, optional), `make` (query, optional), `state` (query, optional), `country` (query, optional), `region` (query, optional), `page` (query, optional) | Search the Hemmings car museum directory |
| `museumsFilters` | `museums_filters` | `hemmings.museums_filters` | `GET /hemmings/museums/filters` | `keyword` (query, optional), `name` (query, optional), `make` (query, optional), `state` (query, optional), `country` (query, optional), `region` (query, optional) | List Hemmings museum directory filters |
| `part` | `part` | `hemmings.part` | `GET /hemmings/parts/lookup` | `url` (query, required) | Look up a Hemmings parts listing |
| `partnerAuctions` | `partner_auctions` | `hemmings.partner_auctions` | `GET /hemmings/auctions/partners` | — | List upcoming Hemmings partner auctions |
| `parts` | `parts` | `hemmings.parts` | `GET /hemmings/parts/search` | `q` (query, optional), `category` (query, optional), `sub_category` (query, optional), `make` (query, optional), `model` (query, optional), `listing_seller_id` (query, optional), `seller_type` (query, optional; values: `dealer`, `private_seller`), `condition` (query, optional; values: `New`, `New Old Stock`, `Refurbished`, `Used`), `is_buynow` (query, optional), `sort` (query, optional; values: `recommended`, `date_new_to_old`, `date_old_to_new`, `price_low_to_high`, `price_high_to_low`, `price_shipping_low_to_high`, `price_shipping_high_to_low`), `page` (query, optional) | Search Hemmings collector parts |
| `partsFilters` | `parts_filters` | `hemmings.parts_filters` | `GET /hemmings/parts/filters` | `q` (query, optional), `category` (query, optional), `sub_category` (query, optional), `make` (query, optional), `model` (query, optional), `listing_seller_id` (query, optional), `seller_type` (query, optional; values: `dealer`, `private_seller`), `condition` (query, optional; values: `New`, `New Old Stock`, `Refurbished`, `Used`), `is_buynow` (query, optional) | Discover Hemmings parts search filters |
| `priceGuide` | `price_guide` | `hemmings.price_guide` | `GET /hemmings/price-guide` | `year` (query, optional), `make` (query, optional), `model` (query, optional) | Get Hemmings historic asking prices |
| `priceGuideSelectors` | `price_guide_selectors` | `hemmings.price_guide_selectors` | `GET /hemmings/price-guide/selectors` | `make` (query, optional) | Discover Hemmings price guide makes and models |
| `search` | `search` | `hemmings.search` | `GET /hemmings/listings/search` | `metro` (query, optional), `browse_category` (query, optional), `dealer` (query, optional), `auction_id` (query, optional), `q` (query, optional), `make` (query, optional), `model` (query, optional), `year` (query, optional), `min_year` (query, optional), `max_year` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `category` (query, optional; values: `exotics`, `classics`, `muscle-cars`, `trucks-suv`, `motorcycles`, `performance-cars`, `restomods-customs`), `transmission_type` (query, optional; values: `auto`, `manual`), `seller_type` (query, optional; values: `private_seller`, `dealer`), `condition` (query, optional; values: `excellent`, `fair`, `good`, `mint`, `project`), `listing_type` (query, optional; values: `auction`, `hemmings_auctions_only`, `hemmings_auctions_no_reserve`, `hemmings_auctions_reserve_met`, `classified`, `make_offer`), `listing_status` (query, optional; values: `available`, `sold`), `country` (query, optional), `zip` (query, optional), `distance` (query, optional; values: `10`, `50`, `100`, `250`, `500`, `1500`), `images_only` (query, optional), `prices_only` (query, optional), `sort` (query, optional; values: `recommended`, `most_popular`, `newest`, `oldest`, `price_asc`, `price_desc`, `year_asc`, `year_desc`), `page` (query, optional), `per_page` (query, optional; values: `30`, `60`, `90`) | Search Hemmings classifieds |
| `soldAuctions` | `sold_auctions` | `hemmings.sold_auctions` | `GET /hemmings/auctions/sold` | — | Get the Hemmings sold auctions snapshot |
| `soldClassifieds` | `sold_classifieds` | `hemmings.sold_classifieds` | `GET /hemmings/listings/sold` | — | Get the Hemmings sold classifieds snapshot |

## Client forms

- JavaScript: import `HemmingsClient` (also exported as `Client`) from `@crawlora-org/hemmings`; use `new HemmingsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `HemmingsClient` (also exported as `Client`) from `crawlora_hemmings`; use `with HemmingsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncHemmingsClient`, used with `async with` and `await`.
- Rust: add `crawlora-hemmings` with Cargo; import `Client` and the generated operation parameter struct, then call `client.hemmings.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
