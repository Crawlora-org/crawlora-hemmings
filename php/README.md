# Crawlora Hemmings API client for PHP (`crawlora/hemmings`)

This PHP package calls Crawlora's hosted Hemmings API at `https://api.crawlora.net/api/v1`. It exposes 25 endpoints covering collector vehicle classifieds, auctions, parts, price guides, dealers, and events. It does not call or scrape Hemmings directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-pricing)

## Install

```sh
composer require crawlora/hemmings
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Hemmings\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("hemmings-catalog", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 25 API operations.

## Supported Hemmings API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hemmings-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-hemmings). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-hemmings/blob/main/docs/usage.md).
