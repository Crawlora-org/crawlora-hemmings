package net.crawlora.hemmings;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Hemmings endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 25;
    public static final List<String> OPERATION_IDS = List.of(
            "hemmings-auction",
            "hemmings-catalog",
            "hemmings-club",
            "hemmings-clubs",
            "hemmings-dealer-showroom",
            "hemmings-dealers",
            "hemmings-dealers-by-location",
            "hemmings-event",
            "hemmings-events",
            "hemmings-events-filters",
            "hemmings-filters",
            "hemmings-listing",
            "hemmings-metros",
            "hemmings-museum",
            "hemmings-museums",
            "hemmings-museums-filters",
            "hemmings-part",
            "hemmings-partner-auctions",
            "hemmings-parts",
            "hemmings-parts-filters",
            "hemmings-price-guide",
            "hemmings-price-guide-selectors",
            "hemmings-search",
            "hemmings-sold-auctions",
            "hemmings-sold-classifieds"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("hemmings-auction", new Operation("hemmings-auction", "GET", "/hemmings/auctions/lookup", Map.ofEntries(Map.entry("auction", new Param("auction", "query", true, "string", List.of(), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of("sold"), "csv"))), List.of("application/json")));
        operations.put("hemmings-partner-auctions", new Operation("hemmings-partner-auctions", "GET", "/hemmings/auctions/partners", Map.of(), List.of("application/json")));
        operations.put("hemmings-sold-auctions", new Operation("hemmings-sold-auctions", "GET", "/hemmings/auctions/sold", Map.of(), List.of("application/json")));
        operations.put("hemmings-catalog", new Operation("hemmings-catalog", "GET", "/hemmings/catalog", Map.ofEntries(Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-clubs", new Operation("hemmings-clubs", "GET", "/hemmings/clubs", Map.ofEntries(Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv")), Map.entry("club_name", new Param("club_name", "query", false, "string", List.of(), "csv")), Map.entry("order_by", new Param("order_by", "query", false, "string", List.of("clubname", "city"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-club", new Operation("hemmings-club", "GET", "/hemmings/clubs/lookup", Map.ofEntries(Map.entry("club_id", new Param("club_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-dealers", new Operation("hemmings-dealers", "GET", "/hemmings/dealers", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("order_by", new Param("order_by", "query", false, "string", List.of("title__asc", "title__desc", "inventory_count__desc", "inventory_count__asc"), "csv"))), List.of("application/json")));
        operations.put("hemmings-dealers-by-location", new Operation("hemmings-dealers-by-location", "GET", "/hemmings/dealers/by-location", Map.ofEntries(Map.entry("location", new Param("location", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-dealer-showroom", new Operation("hemmings-dealer-showroom", "GET", "/hemmings/dealers/showroom", Map.of(), List.of("application/json")));
        operations.put("hemmings-events", new Operation("hemmings-events", "GET", "/hemmings/events", Map.ofEntries(Map.entry("start_date", new Param("start_date", "query", false, "string", List.of(), "csv")), Map.entry("end_date", new Param("end_date", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "string", List.of("Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("date", "state"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-events-filters", new Operation("hemmings-events-filters", "GET", "/hemmings/events/filters", Map.ofEntries(Map.entry("start_date", new Param("start_date", "query", false, "string", List.of(), "csv")), Map.entry("end_date", new Param("end_date", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("auction", "car show", "convention", "flea market", "other", "swap meet", "toy show", "truck show"), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "string", List.of("Mid-Atlantic", "Midwest", "New England", "South", "Southwest", "West"), "csv"))), List.of("application/json")));
        operations.put("hemmings-event", new Operation("hemmings-event", "GET", "/hemmings/events/lookup", Map.ofEntries(Map.entry("listing_id", new Param("listing_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-filters", new Operation("hemmings-filters", "GET", "/hemmings/listings/filters", Map.ofEntries(Map.entry("metro", new Param("metro", "query", false, "string", List.of(), "csv")), Map.entry("browse_category", new Param("browse_category", "query", false, "string", List.of(), "csv")), Map.entry("dealer", new Param("dealer", "query", false, "string", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-listing", new Operation("hemmings-listing", "GET", "/hemmings/listings/lookup", Map.ofEntries(Map.entry("listing", new Param("listing", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-search", new Operation("hemmings-search", "GET", "/hemmings/listings/search", Map.ofEntries(Map.entry("metro", new Param("metro", "query", false, "string", List.of(), "csv")), Map.entry("browse_category", new Param("browse_category", "query", false, "string", List.of(), "csv")), Map.entry("dealer", new Param("dealer", "query", false, "string", List.of(), "csv")), Map.entry("auction_id", new Param("auction_id", "query", false, "integer", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("min_year", new Param("min_year", "query", false, "integer", List.of(), "csv")), Map.entry("max_year", new Param("max_year", "query", false, "integer", List.of(), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "integer", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "integer", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "array", List.of("exotics", "classics", "muscle-cars", "trucks-suv", "motorcycles", "performance-cars", "restomods-customs"), "multi")), Map.entry("transmission_type", new Param("transmission_type", "query", false, "array", List.of("auto", "manual"), "multi")), Map.entry("seller_type", new Param("seller_type", "query", false, "array", List.of("private_seller", "dealer"), "multi")), Map.entry("condition", new Param("condition", "query", false, "array", List.of("excellent", "fair", "good", "mint", "project"), "multi")), Map.entry("listing_type", new Param("listing_type", "query", false, "array", List.of("auction", "hemmings_auctions_only", "hemmings_auctions_no_reserve", "hemmings_auctions_reserve_met", "classified", "make_offer"), "multi")), Map.entry("listing_status", new Param("listing_status", "query", false, "array", List.of("available", "sold"), "multi")), Map.entry("country", new Param("country", "query", false, "array", List.of(), "multi")), Map.entry("zip", new Param("zip", "query", false, "string", List.of(), "csv")), Map.entry("distance", new Param("distance", "query", false, "integer", List.of("10", "50", "100", "250", "500", "1500"), "csv")), Map.entry("images_only", new Param("images_only", "query", false, "boolean", List.of(), "csv")), Map.entry("prices_only", new Param("prices_only", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "most_popular", "newest", "oldest", "price_asc", "price_desc", "year_asc", "year_desc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("30", "60", "90"), "csv"))), List.of("application/json")));
        operations.put("hemmings-sold-classifieds", new Operation("hemmings-sold-classifieds", "GET", "/hemmings/listings/sold", Map.of(), List.of("application/json")));
        operations.put("hemmings-metros", new Operation("hemmings-metros", "GET", "/hemmings/metros", Map.of(), List.of("application/json")));
        operations.put("hemmings-museums", new Operation("hemmings-museums", "GET", "/hemmings/museums", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-museums-filters", new Operation("hemmings-museums-filters", "GET", "/hemmings/museums/filters", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-museum", new Operation("hemmings-museum", "GET", "/hemmings/museums/lookup", Map.ofEntries(Map.entry("museum_id", new Param("museum_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-parts-filters", new Operation("hemmings-parts-filters", "GET", "/hemmings/parts/filters", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("sub_category", new Param("sub_category", "query", false, "string", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv")), Map.entry("listing_seller_id", new Param("listing_seller_id", "query", false, "string", List.of(), "csv")), Map.entry("seller_type", new Param("seller_type", "query", false, "string", List.of("dealer", "private_seller"), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("New", "New Old Stock", "Refurbished", "Used"), "csv")), Map.entry("is_buynow", new Param("is_buynow", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-part", new Operation("hemmings-part", "GET", "/hemmings/parts/lookup", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-parts", new Operation("hemmings-parts", "GET", "/hemmings/parts/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("sub_category", new Param("sub_category", "query", false, "string", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv")), Map.entry("listing_seller_id", new Param("listing_seller_id", "query", false, "string", List.of(), "csv")), Map.entry("seller_type", new Param("seller_type", "query", false, "string", List.of("dealer", "private_seller"), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("New", "New Old Stock", "Refurbished", "Used"), "csv")), Map.entry("is_buynow", new Param("is_buynow", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "date_new_to_old", "date_old_to_new", "price_low_to_high", "price_high_to_low", "price_shipping_low_to_high", "price_shipping_high_to_low"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-price-guide", new Operation("hemmings-price-guide", "GET", "/hemmings/price-guide", Map.ofEntries(Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv")), Map.entry("model", new Param("model", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("hemmings-price-guide-selectors", new Operation("hemmings-price-guide-selectors", "GET", "/hemmings/price-guide/selectors", Map.ofEntries(Map.entry("make", new Param("make", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Hemmings operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object auction(Map<String, ?> params) { return request("hemmings-auction", params); }
    public Object partnerAuctions(Map<String, ?> params) { return request("hemmings-partner-auctions", params); }
    public Object soldAuctions(Map<String, ?> params) { return request("hemmings-sold-auctions", params); }
    public Object catalog(Map<String, ?> params) { return request("hemmings-catalog", params); }
    public Object clubs(Map<String, ?> params) { return request("hemmings-clubs", params); }
    public Object club(Map<String, ?> params) { return request("hemmings-club", params); }
    public Object dealers(Map<String, ?> params) { return request("hemmings-dealers", params); }
    public Object dealersByLocation(Map<String, ?> params) { return request("hemmings-dealers-by-location", params); }
    public Object dealerShowroom(Map<String, ?> params) { return request("hemmings-dealer-showroom", params); }
    public Object events(Map<String, ?> params) { return request("hemmings-events", params); }
    public Object eventsFilters(Map<String, ?> params) { return request("hemmings-events-filters", params); }
    public Object event(Map<String, ?> params) { return request("hemmings-event", params); }
    public Object filters(Map<String, ?> params) { return request("hemmings-filters", params); }
    public Object listing(Map<String, ?> params) { return request("hemmings-listing", params); }
    public Object search(Map<String, ?> params) { return request("hemmings-search", params); }
    public Object soldClassifieds(Map<String, ?> params) { return request("hemmings-sold-classifieds", params); }
    public Object metros(Map<String, ?> params) { return request("hemmings-metros", params); }
    public Object museums(Map<String, ?> params) { return request("hemmings-museums", params); }
    public Object museumsFilters(Map<String, ?> params) { return request("hemmings-museums-filters", params); }
    public Object museum(Map<String, ?> params) { return request("hemmings-museum", params); }
    public Object partsFilters(Map<String, ?> params) { return request("hemmings-parts-filters", params); }
    public Object part(Map<String, ?> params) { return request("hemmings-part", params); }
    public Object parts(Map<String, ?> params) { return request("hemmings-parts", params); }
    public Object priceGuide(Map<String, ?> params) { return request("hemmings-price-guide", params); }
    public Object priceGuideSelectors(Map<String, ?> params) { return request("hemmings-price-guide-selectors", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
