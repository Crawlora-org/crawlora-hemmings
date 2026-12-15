# Crawlora Hemmings API client for Ruby (`crawlora-hemmings`)

This Ruby gem calls Crawlora's hosted Hemmings API at `https://api.crawlora.net/api/v1`. It exposes 25 endpoints covering collector vehicle classifieds, auctions, parts, price guides, dealers, and events; it does not call or scrape Hemmings directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-pricing)

## Install

```ruby
gem "crawlora-hemmings"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/hemmings"

client = Crawlora::Hemmings::Client.new
result = client.request("hemmings-catalog", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 25 API operations.

```ruby
client = Crawlora::Hemmings::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Hemmings API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-hemmings) for account setup, the API operation reference, and release history.
