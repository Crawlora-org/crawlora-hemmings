require "json"
require "net/http"
require "uri"

module Crawlora
  module Hemmings
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"hemmings-auction": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-auction", "method": "GET", "params": [{"description": "Canonical auction slug ending in its numeric ID", "in": "query", "name": "auction", "required": true, "type": "string", "x-example": "2009-heuer-other-indian-wells-ca-149568"}, {"description": "Use sold for the published sold-lot path", "enum": ["sold"], "in": "query", "name": "state", "type": "string"}], "path": "/hemmings/auctions/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "auction", "required": true, "type": "string"}, {"enum": ["sold"], "in": "query", "name": "state", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-catalog": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-catalog", "method": "GET", "params": [{"description": "Canonical Hemmings make slug, such as ford or abbott-detroit", "in": "query", "name": "make", "type": "string"}, {"description": "Canonical Hemmings model slug, such as mustang. Requires make", "in": "query", "name": "model", "type": "string"}], "path": "/hemmings/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-club": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-club", "method": "GET", "params": [{"description": "Club id from hemmings-clubs", "in": "query", "name": "club_id", "required": true, "type": "string", "x-example": "1429528"}], "path": "/hemmings/clubs/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "club_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-clubs": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-clubs", "method": "GET", "params": [{"description": "Make slug from hemmings-catalog", "in": "query", "name": "make", "type": "string", "x-example": "ford"}, {"description": "Model slug; requires make", "in": "query", "name": "model", "type": "string", "x-example": "mustang"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "MI"}, {"description": "Club name text", "in": "query", "name": "club_name", "type": "string", "x-example": "mustang"}, {"description": "Sort column", "enum": ["clubname", "city"], "in": "query", "name": "order_by", "type": "string"}, {"description": "Page number starting at 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/clubs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "club_name", "type": "string"}, {"enum": ["clubname", "city"], "in": "query", "name": "order_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-dealer-showroom": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-dealer-showroom", "method": "GET", "params": [], "path": "/hemmings/dealers/showroom", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-dealers": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-dealers", "method": "GET", "params": [{"description": "Page number starting at 1", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Dealer directory ordering", "enum": ["title__asc", "title__desc", "inventory_count__desc", "inventory_count__asc"], "in": "query", "name": "order_by", "type": "string"}], "path": "/hemmings/dealers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"enum": ["title__asc", "title__desc", "inventory_count__desc", "inventory_count__asc"], "in": "query", "name": "order_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-dealers-by-location": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-dealers-by-location", "method": "GET", "params": [{"description": "Place text, such as Detroit, MI", "in": "query", "name": "location", "required": true, "type": "string", "x-example": "Detroit, MI"}], "path": "/hemmings/dealers/by-location", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "location", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-event": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-event", "method": "GET", "params": [{"description": "Calendar listing id from hemmings-events", "in": "query", "name": "listing_id", "required": true, "type": "string", "x-example": "66856"}], "path": "/hemmings/events/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-events": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-events", "method": "GET", "params": [{"description": "First event date, YYYY-MM-DD", "in": "query", "name": "start_date", "type": "string", "x-example": "2027-01-01"}, {"description": "Last event date, YYYY-MM-DD", "in": "query", "name": "end_date", "type": "string", "x-example": "2027-03-31"}, {"description": "Event type", "enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "PA"}, {"description": "Region", "enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}, {"default": "date", "description": "Sort order", "enum": ["date", "state"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page number starting at 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}, {"enum": ["date", "state"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-events-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-events-filters", "method": "GET", "params": [{"description": "First event date, YYYY-MM-DD", "in": "query", "name": "start_date", "type": "string", "x-example": "2027-01-01"}, {"description": "Last event date, YYYY-MM-DD", "in": "query", "name": "end_date", "type": "string", "x-example": "2027-12-31"}, {"description": "Event type", "enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"description": "Two-letter state or province code", "in": "query", "name": "state", "type": "string", "x-example": "PA"}, {"description": "Region", "enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}], "path": "/hemmings/events/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"enum": ["auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"enum": ["Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"], "in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-filters", "method": "GET", "params": [{"description": "Native Hemmings metro browse slug", "in": "query", "name": "metro", "type": "string"}, {"description": "Native category-page slug distinct from the category facet", "in": "query", "name": "browse_category", "type": "string"}, {"description": "Native dealer-page slug", "in": "query", "name": "dealer", "type": "string"}, {"description": "Canonical Hemmings make slug", "in": "query", "name": "make", "type": "string"}, {"description": "Canonical model slug under the selected make", "in": "query", "name": "model", "type": "string"}], "path": "/hemmings/listings/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "metro", "type": "string"}, {"in": "query", "name": "browse_category", "type": "string"}, {"in": "query", "name": "dealer", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-listing": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-listing", "method": "GET", "params": [{"description": "Canonical listing slug ending in its numeric listing ID", "in": "query", "name": "listing", "required": true, "type": "string", "x-example": "1941-cadillac-series-62-pittsburgh-pa-2881268"}], "path": "/hemmings/listings/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-metros": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-metros", "method": "GET", "params": [], "path": "/hemmings/metros", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-museum": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-museum", "method": "GET", "params": [{"description": "Museum id from hemmings-museums", "in": "query", "name": "museum_id", "required": true, "type": "string", "x-example": "12510"}], "path": "/hemmings/museums/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "museum_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-museums": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-museums", "method": "GET", "params": [{"description": "Keyword", "in": "query", "name": "keyword", "type": "string", "x-example": "tucker"}, {"description": "Museum name text", "in": "query", "name": "name", "type": "string", "x-example": "gilmore"}, {"description": "Featured-make facet value", "in": "query", "name": "make", "type": "string", "x-example": "Ford"}, {"description": "State facet value", "in": "query", "name": "state", "type": "string", "x-example": "MI"}, {"description": "Country facet value", "in": "query", "name": "country", "type": "string", "x-example": "GB"}, {"description": "Region facet value", "in": "query", "name": "region", "type": "string", "x-example": "Midwest"}, {"description": "Page number starting at 1", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/museums", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "name", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-museums-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-museums-filters", "method": "GET", "params": [{"description": "Keyword", "in": "query", "name": "keyword", "type": "string", "x-example": "tucker"}, {"description": "Museum name text", "in": "query", "name": "name", "type": "string", "x-example": "gilmore"}, {"description": "Featured-make facet value", "in": "query", "name": "make", "type": "string", "x-example": "Ford"}, {"description": "State facet value", "in": "query", "name": "state", "type": "string", "x-example": "MI"}, {"description": "Country facet value", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Region facet value", "in": "query", "name": "region", "type": "string", "x-example": "Midwest"}], "path": "/hemmings/museums/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "name", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "state", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-part": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-part", "method": "GET", "params": [{"description": "Published Hemmings part URL from parts search", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.hemmings.com/parts/item/other/all/1951-holley-carburetor/29071.html"}], "path": "/hemmings/parts/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-partner-auctions": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-partner-auctions", "method": "GET", "params": [], "path": "/hemmings/auctions/partners", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-parts": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-parts", "method": "GET", "params": [{"description": "Part keyword search", "in": "query", "name": "q", "type": "string"}, {"description": "Category slug from the native parts facets", "in": "query", "name": "category", "type": "string"}, {"description": "Subcategory slug from the selected category's facets", "in": "query", "name": "sub_category", "type": "string"}, {"description": "Make slug from the native parts facets", "in": "query", "name": "make", "type": "string"}, {"description": "Model slug from the selected make's facets", "in": "query", "name": "model", "type": "string"}, {"description": "Seller ID from a published seller link", "in": "query", "name": "listing_seller_id", "type": "string"}, {"description": "Seller type", "enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"description": "Part condition", "enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"description": "True for Purchase Now, false for Other", "in": "query", "name": "is_buynow", "type": "boolean"}, {"description": "Published parts sort", "enum": ["recommended", "date_new_to_old", "date_old_to_new", "price_low_to_high", "price_high_to_low", "price_shipping_low_to_high", "price_shipping_high_to_low"], "in": "query", "name": "sort", "type": "string"}, {"description": "One-based page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/hemmings/parts/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "listing_seller_id", "type": "string"}, {"enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "is_buynow", "type": "boolean"}, {"enum": ["recommended", "date_new_to_old", "date_old_to_new", "price_low_to_high", "price_high_to_low", "price_shipping_low_to_high", "price_shipping_high_to_low"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-parts-filters": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-parts-filters", "method": "GET", "params": [{"description": "Part keyword scope", "in": "query", "name": "q", "type": "string"}, {"description": "Category slug from the native parts facets", "in": "query", "name": "category", "type": "string"}, {"description": "Subcategory slug from the selected category's facets. Requires category", "in": "query", "name": "sub_category", "type": "string"}, {"description": "Make slug from the native parts facets", "in": "query", "name": "make", "type": "string"}, {"description": "Model slug from the selected make's facets. Requires make", "in": "query", "name": "model", "type": "string"}, {"description": "Seller ID from a published seller link", "in": "query", "name": "listing_seller_id", "type": "string"}, {"description": "Seller type", "enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"description": "Part condition", "enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"description": "True for Purchase Now, false for Other", "in": "query", "name": "is_buynow", "type": "boolean"}], "path": "/hemmings/parts/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "sub_category", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "listing_seller_id", "type": "string"}, {"enum": ["dealer", "private_seller"], "in": "query", "name": "seller_type", "type": "string"}, {"enum": ["New", "New Old Stock", "Refurbished", "Used"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "is_buynow", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "hemmings-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-price-guide", "method": "GET", "params": [{"description": "Vehicle model year. Omit to include all years.", "in": "query", "maximum": 9999, "minimum": 1, "name": "year", "type": "integer"}, {"description": "Exact price guide make value. Omit to include all makes.", "in": "query", "name": "make", "type": "string"}, {"description": "Exact model value under the selected make. Requires make.", "in": "query", "name": "model", "type": "string"}], "path": "/hemmings/price-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-price-guide-selectors": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-price-guide-selectors", "method": "GET", "params": [{"description": "Exact price guide make value, such as ford or abbott_detroit", "in": "query", "name": "make", "type": "string"}], "path": "/hemmings/price-guide/selectors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "make", "type": "string"}], "security": ["ApiKeyAuth"]}, "hemmings-search": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-search", "method": "GET", "params": [{"description": "Native Hemmings metro browse slug", "in": "query", "name": "metro", "type": "string"}, {"description": "Native category-page slug distinct from the category facet", "in": "query", "name": "browse_category", "type": "string"}, {"description": "Native dealer-page slug", "in": "query", "name": "dealer", "type": "string"}, {"description": "Event id from hemmings-partner-auctions. Supports the first page only and must be used without other filters", "in": "query", "minimum": 1, "name": "auction_id", "type": "integer"}, {"description": "Search text", "in": "query", "name": "q", "type": "string"}, {"description": "Canonical Hemmings make slug from hemmings-catalog", "in": "query", "name": "make", "type": "string"}, {"description": "Canonical model slug under the selected make, from hemmings-catalog", "in": "query", "name": "model", "type": "string"}, {"description": "Exact year across all makes or within a selected make or model. Cannot be combined with year bounds", "in": "query", "name": "year", "type": "integer"}, {"description": "Minimum model year", "in": "query", "name": "min_year", "type": "integer"}, {"description": "Maximum model year", "in": "query", "name": "max_year", "type": "integer"}, {"description": "Minimum asking price in whole dollars", "in": "query", "name": "min_price", "type": "integer"}, {"description": "Maximum asking price in whole dollars", "in": "query", "name": "max_price", "type": "integer"}, {"collectionFormat": "multi", "description": "Repeat for each native category", "in": "query", "items": {"enum": ["exotics", "classics", "muscle-cars", "trucks-suv", "motorcycles", "performance-cars", "restomods-customs"], "type": "string"}, "name": "category", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native transmission type", "in": "query", "items": {"enum": ["auto", "manual"], "type": "string"}, "name": "transmission_type", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native seller type", "in": "query", "items": {"enum": ["private_seller", "dealer"], "type": "string"}, "name": "seller_type", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native condition", "in": "query", "items": {"enum": ["excellent", "fair", "good", "mint", "project"], "type": "string"}, "name": "condition", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native buying format", "in": "query", "items": {"enum": ["auction", "hemmings_auctions_only", "hemmings_auctions_no_reserve", "hemmings_auctions_reserve_met", "classified", "make_offer"], "type": "string"}, "name": "listing_type", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat for each native listing status", "in": "query", "items": {"enum": ["available", "sold"], "type": "string"}, "name": "listing_status", "type": "array"}, {"collectionFormat": "multi", "description": "Repeat the exact country labels from hemmings-filters, such as United States or Canada", "in": "query", "items": {"type": "string"}, "name": "country", "type": "array"}, {"description": "ZIP or postal code for the location filter", "in": "query", "name": "zip", "type": "string"}, {"description": "Distance in miles from zip. Requires zip", "enum": [10, 50, 100, 250, 500, 1500], "in": "query", "name": "distance", "type": "integer"}, {"description": "Require a listing photo", "in": "query", "name": "images_only", "type": "boolean"}, {"description": "Require an advertised price", "in": "query", "name": "prices_only", "type": "boolean"}, {"description": "Ordering by recommendation, popularity, listing date, current price, or model year", "enum": ["recommended", "most_popular", "newest", "oldest", "price_asc", "price_desc", "year_asc", "year_desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page", "enum": [30, 60, 90], "in": "query", "name": "per_page", "type": "integer"}], "path": "/hemmings/listings/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "metro", "type": "string"}, {"in": "query", "name": "browse_category", "type": "string"}, {"in": "query", "name": "dealer", "type": "string"}, {"in": "query", "name": "auction_id", "type": "integer"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "min_year", "type": "integer"}, {"in": "query", "name": "max_year", "type": "integer"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"collectionFormat": "multi", "enum": ["exotics", "classics", "muscle-cars", "trucks-suv", "motorcycles", "performance-cars", "restomods-customs"], "in": "query", "name": "category", "type": "array"}, {"collectionFormat": "multi", "enum": ["auto", "manual"], "in": "query", "name": "transmission_type", "type": "array"}, {"collectionFormat": "multi", "enum": ["private_seller", "dealer"], "in": "query", "name": "seller_type", "type": "array"}, {"collectionFormat": "multi", "enum": ["excellent", "fair", "good", "mint", "project"], "in": "query", "name": "condition", "type": "array"}, {"collectionFormat": "multi", "enum": ["auction", "hemmings_auctions_only", "hemmings_auctions_no_reserve", "hemmings_auctions_reserve_met", "classified", "make_offer"], "in": "query", "name": "listing_type", "type": "array"}, {"collectionFormat": "multi", "enum": ["available", "sold"], "in": "query", "name": "listing_status", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "country", "type": "array"}, {"in": "query", "name": "zip", "type": "string"}, {"enum": ["10", "50", "100", "250", "500", "1500"], "in": "query", "name": "distance", "type": "integer"}, {"in": "query", "name": "images_only", "type": "boolean"}, {"in": "query", "name": "prices_only", "type": "boolean"}, {"enum": ["recommended", "most_popular", "newest", "oldest", "price_asc", "price_desc", "year_asc", "year_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["30", "60", "90"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hemmings-sold-auctions": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-sold-auctions", "method": "GET", "params": [], "path": "/hemmings/auctions/sold", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hemmings-sold-classifieds": {"bodyParam": null, "bodyRequired": false, "id": "hemmings-sold-classifieds", "method": "GET", "params": [], "path": "/hemmings/listings/sold", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["hemmings-auction", "hemmings-catalog", "hemmings-club", "hemmings-clubs", "hemmings-dealer-showroom", "hemmings-dealers", "hemmings-dealers-by-location", "hemmings-event", "hemmings-events", "hemmings-events-filters", "hemmings-filters", "hemmings-listing", "hemmings-metros", "hemmings-museum", "hemmings-museums", "hemmings-museums-filters", "hemmings-part", "hemmings-partner-auctions", "hemmings-parts", "hemmings-parts-filters", "hemmings-price-guide", "hemmings-price-guide-selectors", "hemmings-search", "hemmings-sold-auctions", "hemmings-sold-classifieds"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-hemmings-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('auction') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-auction', params, response_type: response_type)
      end
      define_method('partner_auctions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-partner-auctions', params, response_type: response_type)
      end
      define_method('sold_auctions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-sold-auctions', params, response_type: response_type)
      end
      define_method('catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-catalog', params, response_type: response_type)
      end
      define_method('clubs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-clubs', params, response_type: response_type)
      end
      define_method('club') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-club', params, response_type: response_type)
      end
      define_method('dealers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-dealers', params, response_type: response_type)
      end
      define_method('dealers_by_location') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-dealers-by-location', params, response_type: response_type)
      end
      define_method('dealer_showroom') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-dealer-showroom', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-events', params, response_type: response_type)
      end
      define_method('events_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-events-filters', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-event', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-filters', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-listing', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-search', params, response_type: response_type)
      end
      define_method('sold_classifieds') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-sold-classifieds', params, response_type: response_type)
      end
      define_method('metros') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-metros', params, response_type: response_type)
      end
      define_method('museums') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-museums', params, response_type: response_type)
      end
      define_method('museums_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-museums-filters', params, response_type: response_type)
      end
      define_method('museum') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-museum', params, response_type: response_type)
      end
      define_method('parts_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-parts-filters', params, response_type: response_type)
      end
      define_method('part') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-part', params, response_type: response_type)
      end
      define_method('parts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-parts', params, response_type: response_type)
      end
      define_method('price_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-price-guide', params, response_type: response_type)
      end
      define_method('price_guide_selectors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hemmings-price-guide-selectors', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
