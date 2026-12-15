<?php

declare(strict_types=1);

namespace Crawlora\Hemmings;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'hemmings';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 25;
    public const OPERATION_IDS = ["hemmings-auction", "hemmings-catalog", "hemmings-club", "hemmings-clubs", "hemmings-dealer-showroom", "hemmings-dealers", "hemmings-dealers-by-location", "hemmings-event", "hemmings-events", "hemmings-events-filters", "hemmings-filters", "hemmings-listing", "hemmings-metros", "hemmings-museum", "hemmings-museums", "hemmings-museums-filters", "hemmings-part", "hemmings-partner-auctions", "hemmings-parts", "hemmings-parts-filters", "hemmings-price-guide", "hemmings-price-guide-selectors", "hemmings-search", "hemmings-sold-auctions", "hemmings-sold-classifieds"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"hemmings-auction": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-auction", "method": "GET", "params": [{"description": "Canonical auction slug ending in its numeric ID", "in": "query", "name": "auction", "required": true, "type": "string", "x-example": "2009-heuer-other-indian-wells-ca-149568"}, {"description": "Use sold for the published sold-lot path", "enum": ["sold"], "in": "query", "name": "state", "type": "string"}], "path": "/hemmings/auctions/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "auction", "required": true, "type": "string"}, {"enum": ["sold"], "in": "query", "name": "state", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-catalog": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-catalog", "method": "GET", "params": [{"description": "Canonical Hemmings make slug, such as ford or abbott-detroit", "in": "query", "name": "make", "type": "string"}, {"description": "Canonical Hemmings model slug, such as mustang. Requires make", "in": "query", "name": "model", "type": "string"}], "path": "/hemmings/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-club": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-club", "method": "GET", "params": [{"description": "Club id from hemmings-clubs", "in": "query", "name": "club_id", "required": true, "type": "string", "x-example": "1429528"}], "path": "/hemmings/clubs/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "club_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-clubs": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-clubs", "method": "GET", "params": [{"description": "Make slug from hemmings-catalog", "in": "query", "name": "make", "type": "string", "x-example": "ford"}, {"description": "Model slug; requires make", "in": "query", "name": "model", "type": "string", "x-example": "mustang"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "MI"}, {"description": "Club name text", "in": "query", "name": "club_name", "type": "string", "x-example": "mustang"}, {"description": "Sort column", "enum": ["clubname", "city"], "in": "query", "name": "order_by", "type": "string"}, {"description": "Page number starting at 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/clubs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "club_name", "type": "string"}, {"enum": ["clubname", "city"], "in": "query", "name": "order_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-dealer-showroom": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-dealer-showroom", "method": "GET", "params": [], "path": "/hemmings/dealers/showroom", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-dealers": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-dealers", "method": "GET", "params": [{"description": "Page number starting at 1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Dealer directory ordering", "enum": ["title__asc", "title__desc", "inventory_count__desc", "inventory_count__asc"], "in": "query", "name": "order_by", "type": "string"}], "path": "/hemmings/dealers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"enum": ["title__asc", "title__desc", "inventory_count__desc", "inventory_count__asc"], "in": "query", "name": "order_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-dealers-by-location": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-dealers-by-location", "method": "GET", "params": [{"description": "Place text, such as Detroit, MI", "in": "query", "name": "location", "required": true, "type": "string", "x-example": "Detroit, MI"}], "path": "/hemmings/dealers/by-location", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "location", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-event": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-event", "method": "GET", "params": [{"description": "Calendar listing id from hemmings-events", "in": "query", "name": "listing_id", "required": true, "type": "string", "x-example": "66856"}], "path": "/hemmings/events/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-events": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-events", "method": "GET", "params": [{"description": "First event date, YYYY-MM-DD", "in": "query", "name": "start_date", "type": "string", "x-example": "2027-01-01"}, {"description": "Last event date, YYYY-MM-DD", "in": "query", "name": "end_date", "type": "string", "x-example": "2027-03-31"}, {"description": "Event type", "enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "PA"}, {"description": "Region", "enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}, {"default": "date", "description": "Sort order", "enum": ["date", "state"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page number starting at 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}, {"enum": ["date", "state"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-events-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-events-filters", "method": "GET", "params": [{"description": "First event date, YYYY-MM-DD", "in": "query", "name": "start_date", "type": "string", "x-example": "2027-01-01"}, {"description": "Last event date, YYYY-MM-DD", "in": "query", "name": "end_date", "type": "string", "x-example": "2027-12-31"}, {"description": "Event type", "enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "PA"}, {"description": "Region", "enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}], "path": "/hemmings/events/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-filters", "method": "GET", "params": [{"description": "Native Hemmings metro browse slug", "in": "query", "name": "metro", "type": "string"}, {"description": "Native category-page slug distinct from the category facet", "in": "query", "name": "browse_category", "type": "string"}, {"description": "Native dealer-page slug", "in": "query", "name": "dealer", "type": "string"}, {"description": "Canonical Hemmings make slug", "in": "query", "name": "make", "type": "string"}, {"description": "Canonical model slug under the selected make", "in": "query", "name": "model", "type": "string"}], "path": "/hemmings/listings/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "metro", "type": "string"}, {"in": "query", "name": "browse_category", "type": "string"}, {"in": "query", "name": "dealer", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-listing": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-listing", "method": "GET", "params": [{"description": "Canonical listing slug ending in its numeric listing ID", "in": "query", "name": "listing", "required": true, "type": "string", "x-example": "1941-cadillac-series-62-pittsburgh-pa-2881268"}], "path": "/hemmings/listings/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-metros": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-metros", "method": "GET", "params": [], "path": "/hemmings/metros", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-museum": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-museum", "method": "GET", "params": [{"description": "Museum id from hemmings-museums", "in": "query", "name": "museum_id", "required": true, "type": "string", "x-example": "12510"}], "path": "/hemmings/museums/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "museum_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-museums": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-museums", "method": "GET", "params": [{"description": "Keyword", "in": "query", "name": "keyword", "type": "string", "x-example": "tucker"}, {"description": "Museum name text", "in": "query", "name": "name", "type": "string", "x-example": "gilmore"}, {"description": "Featured-make facet value", "in": "query", "name": "make", "type": "string", "x-example": "Ford"}, {"description": "State facet value", "in": "query", "name": "state", "type": "string", "x-example": "MI"}, {"description": "Country facet value", "in": "query", "name": "country", "type": "string", "x-example": "GB"}, {"description": "Region facet value", "in": "query", "name": "region", "type": "string", "x-example": "Midwest"}, {"description": "Page number starting at 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/museums", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "name", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-museums-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-museums-filters", "method": "GET", "params": [{"description": "Keyword", "in": "query", "name": "keyword", "type": "string", "x-example": "tucker"}, {"description": "Museum name text", "in": "query", "name": "name", "type": "string", "x-example": "gilmore"}, {"description": "Featured-make facet value", "in": "query", "name": "make", "type": "string", "x-example": "Ford"}, {"description": "State facet value", "in": "query", "name": "state", "type": "string", "x-example": "MI"}, {"description": "Country facet value", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Region facet value", "in": "query", "name": "region", "type": "string", "x-example": "Midwest"}], "path": "/hemmings/museums/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "name", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-part": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-part", "method": "GET", "params": [{"description": "Published Hemmings part URL from parts search", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.hemmings.com/parts/item/other/all/1951-holley-carburetor/29071.html"}], "path": "/hemmings/parts/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-partner-auctions": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-partner-auctions", "method": "GET", "params": [], "path": "/hemmings/auctions/partners", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-parts": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-parts", "method": "GET", "params": [{"description": "Part keyword search", "in": "query", "name": "q", "type": "string"}, {"description": "Category slug from the native parts facets", "in": "query", "name": "category", "type": "string"}, {"description": "Subcategory slug from the selected category's facets", "in": "query", "name": "sub_category", "type": "string"}, {"description": "Make slug from the native parts facets", "in": "query", "name": "make", "type": "string"}, {"description": "Model slug from the selected make's facets", "in": "query", "name": "model", "type": "string"}, {"description": "Seller ID from a published seller link", "in": "query", "name": "listing_seller_id", "type": "string"}, {"description": "Seller type", "enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"description": "Part condition", "enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"description": "True for Purchase Now, false for Other", "in": "query", "name": "is_buynow", "type": "boolean"}, {"description": "Published parts sort", "enum": ["recommended", "date_new_to_old", "date_old_to_new", "price_low_to_high", "price_high_to_low", "price_shipping_low_to_high", "price_shipping_high_to_low"], "in": "query", "name": "sort", "type": "string"}, {"description": "One-based page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/parts/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "listing_seller_id", "type": "string"}, {"enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "is_buynow", "type": "boolean"}, {"enum": ["recommended", "date_new_to_old", "date_old_to_new", "price_low_to_high", "price_high_to_low", "price_shipping_low_to_high", "price_shipping_high_to_low"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-parts-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-parts-filters", "method": "GET", "params": [{"description": "Part keyword scope", "in": "query", "name": "q", "type": "string"}, {"description": "Category slug from the native parts facets", "in": "query", "name": "category", "type": "string"}, {"description": "Subcategory slug from the selected category's facets. Requires category", "in": "query", "name": "sub_category", "type": "string"}, {"description": "Make slug from the native parts facets", "in": "query", "name": "make", "type": "string"}, {"description": "Model slug from the selected make's facets. Requires make", "in": "query", "name": "model", "type": "string"}, {"description": "Seller ID from a published seller link", "in": "query", "name": "listing_seller_id", "type": "string"}, {"description": "Seller type", "enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"description": "Part condition", "enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"description": "True for Purchase Now, false for Other", "in": "query", "name": "is_buynow", "type": "boolean"}], "path": "/hemmings/parts/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "listing_seller_id", "type": "string"}, {"enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "is_buynow", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "hemmings-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-price-guide", "method": "GET", "params": [{"description": "Vehicle model year. Omit to include all years.", "in": "query", "maximum": 9999, "minimum": 1, "name": "year", "type": "integer"}, {"description": "Exact price guide make value. Omit to include all makes.", "in": "query", "name": "make", "type": "string"}, {"description": "Exact model value under the selected make. Requires make.", "in": "query", "name": "model", "type": "string"}], "path": "/hemmings/price-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-price-guide-selectors": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-price-guide-selectors", "method": "GET", "params": [{"description": "Exact price guide make value, such as ford or abbott_detroit", "in": "query", "name": "make", "type": "string"}], "path": "/hemmings/price-guide/selectors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "make", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-search": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-search", "method": "GET", "params": [{"description": "Native Hemmings metro browse slug", "in": "query", "name": "metro", "type": "string"}, {"description": "Native category-page slug distinct from the category facet", "in": "query", "name": "browse_category", "type": "string"}, {"description": "Native dealer-page slug", "in": "query", "name": "dealer", "type": "string"}, {"description": "Event id from hemmings-partner-auctions. Supports the first page only and must be used without other filters", "in": "query", "minimum": 1, "name": "auction_id", "type": "integer"}, {"description": "Search text", "in": "query", "name": "q", "type": "string"}, {"description": "Canonical Hemmings make slug from hemmings-catalog", "in": "query", "name": "make", "type": "string"}, {"description": "Canonical model slug under the selected make, from hemmings-catalog", "in": "query", "name": "model", "type": "string"}, {"description": "Exact year across all makes or within a selected make or model. Cannot be combined with year bounds", "in": "query", "name": "year", "type": "integer"}, {"description": "Minimum model year", "in": "query", "name": "min_year", "type": "integer"}, {"description": "Maximum model year", "in": "query", "name": "max_year", "type": "integer"}, {"description": "Minimum asking price in whole dollars", "in": "query", "name": "min_price", "type": "integer"}, {"description": "Maximum asking price in whole dollars", "in": "query", "name": "max_price", "type": "integer"}, {"collectionFormat": "multi", "description": "Repeat for each native category", "in": "query", "items": {"enum": ["exotics", "classics", "muscle-cars", "trucks-suv", "motorcycles", "performance-cars", "restomods-customs"], "type": "string"}, "name": "category", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native transmission type", "in": "query", "items": {"enum": ["auto", "manual"], "type": "string"}, "name": "transmission_type", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native seller type", "in": "query", "items": {"enum": ["private_seller", "dealer"], "type": "string"}, "name": "seller_type", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native condition", "in": "query", "items": {"enum": ["excellent", "fair", "good", "mint", "project"], "type": "string"}, "name": "condition", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native buying format", "in": "query", "items": {"enum": ["auction", "hemmings_auctions_only", "hemmings_auctions_no_reserve", "hemmings_auctions_reserve_met", "classified", "make_offer"], "type": "string"}, "name": "listing_type", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native listing status", "in": "query", "items": {"enum": ["available", "sold"], "type": "string"}, "name": "listing_status", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat the exact country labels from hemmings-filters, such as United States or Canada", "in": "query", "items": {"type": "string"}, "name": "country", "type": "array"}, {"description": "ZIP or postal code for the location filter", "in": "query", "name": "zip", "type": "string"}, {"description": "Distance in miles from zip. Requires zip", "enum": [10, 50, 100, 250, 500, 1500], "in": "query", "name": "distance", "type": "integer"}, {"description": "Require a listing photo", "in": "query", "name": "images_only", "type": "boolean"}, {"description": "Require an advertised price", "in": "query", "name": "prices_only", "type": "boolean"}, {"description": "Ordering by recommendation, popularity, listing date, current price, or model year", "enum": ["recommended", "most_popular", "newest", "oldest", "price_asc", "price_desc", "year_asc", "year_desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page", "enum": [30, 60, 90], "in": "query", "name": "per_page", "type": "integer"}], "path": "/hemmings/listings/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "metro", "type": "string"}, {"in": "query", "name": "browse_category", "type": "string"}, {"in": "query", "name": "dealer", "type": "string"}, {"in": "query", "name": "auction_id", "type": "integer"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "min_year", "type": "integer"}, {"in": "query", "name": "max_year", "type": "integer"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"collectionFormat": "multi", "enum": ["exotics", "classics", "muscle-cars", "trucks-suv", "motorcycles", "performance-cars", "restomods-customs"], "in": "query", "name": "category", "type": "array"}, {"collectionFormat": "multi", "enum": ["auto", "manual"], "in": "query", "name": "transmission_type", "type": "array"}, {"collectionFormat": "multi", "enum": ["private_seller", "dealer"], "in": "query", "name": "seller_type", "type": "array"}, {"collectionFormat": "multi", "enum": ["excellent", "fair", "good", "mint", "project"], "in": "query", "name": "condition", "type": "array"}, {"collectionFormat": "multi", "enum": ["auction", "hemmings_auctions_only", "hemmings_auctions_no_reserve", "hemmings_auctions_reserve_met", "classified", "make_offer"], "in": "query", "name": "listing_type", "type": "array"}, {"collectionFormat": "multi", "enum": ["available", "sold"], "in": "query", "name": "listing_status", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "country", "type": "array"}, {"in": "query", "name": "zip", "type": "string"}, {"enum": ["10", "50", "100", "250", "500", "1500"], "in": "query", "name": "distance", "type": "integer"}, {"in": "query", "name": "images_only", "type": "boolean"}, {"in": "query", "name": "prices_only", "type": "boolean"}, {"enum": ["recommended", "most_popular", "newest", "oldest", "price_asc", "price_desc", "year_asc", "year_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["30", "60", "90"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-sold-auctions": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-sold-auctions", "method": "GET", "params": [], "path": "/hemmings/auctions/sold", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-sold-classifieds": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-sold-classifieds", "method": "GET", "params": [], "path": "/hemmings/listings/sold", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-hemmings-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function auction(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-auction", $params, $responseType);
    }
    public function partner_auctions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-partner-auctions", $params, $responseType);
    }
    public function sold_auctions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-sold-auctions", $params, $responseType);
    }
    public function catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-catalog", $params, $responseType);
    }
    public function clubs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-clubs", $params, $responseType);
    }
    public function club(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-club", $params, $responseType);
    }
    public function dealers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-dealers", $params, $responseType);
    }
    public function dealers_by_location(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-dealers-by-location", $params, $responseType);
    }
    public function dealer_showroom(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-dealer-showroom", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-events", $params, $responseType);
    }
    public function events_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-events-filters", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-event", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-filters", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-listing", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-search", $params, $responseType);
    }
    public function sold_classifieds(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-sold-classifieds", $params, $responseType);
    }
    public function metros(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-metros", $params, $responseType);
    }
    public function museums(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-museums", $params, $responseType);
    }
    public function museums_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-museums-filters", $params, $responseType);
    }
    public function museum(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-museum", $params, $responseType);
    }
    public function parts_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-parts-filters", $params, $responseType);
    }
    public function part(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-part", $params, $responseType);
    }
    public function parts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-parts", $params, $responseType);
    }
    public function price_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-price-guide", $params, $responseType);
    }
    public function price_guide_selectors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hemmings-price-guide-selectors", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
