from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelHemmingsSourceObject = dict[str, Any]

ModelHemmingsPriceGuideSummary = TypedDict('ModelHemmingsPriceGuideSummary', {
    'ad_count': NotRequired[int],
    'ad_count_text': NotRequired[str],
    'average_asking_price': NotRequired[str],
    'heading': NotRequired[str],
    'highest_asking_price': NotRequired[str],
    'lowest_asking_price': NotRequired[str],
    'window_years': NotRequired[int],
}, total=False)

ModelHemmingsPartsPage = TypedDict('ModelHemmingsPartsPage', {
    'metadata': NotRequired[dict[str, Any]],
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'parts': NotRequired[list[ModelHemmingsPartListing]],
    'total': NotRequired[int],
}, total=False)

ModelHemmingsPartListing = TypedDict('ModelHemmingsPartListing', {
    'details': NotRequired[dict[str, str]],
    'id': NotRequired[str],
    'links': NotRequired[list[ModelHemmingsPartLink]],
    'photo_count': NotRequired[int],
    'price_text': NotRequired[str],
    'text': NotRequired[str],
    'thumbnail': NotRequired[str],
    'thumbnail_alt': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsPartLink = TypedDict('ModelHemmingsPartLink', {
    'label': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsPartsFilters = TypedDict('ModelHemmingsPartsFilters', {
    'facets': NotRequired[dict[str, Any]],
    'selected': NotRequired[dict[str, str]],
    'sort_options': NotRequired[dict[str, Any]],
}, total=False)

ModelHemmingsMuseum = TypedDict('ModelHemmingsMuseum', {
    'address': NotRequired[str],
    'admission': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'email': NotRequired[str],
    'fax': NotRequired[str],
    'fields': NotRequired[list[ModelHemmingsLabeledField]],
    'museum_id': NotRequired[int],
    'name': NotRequired[str],
    'open_hours': NotRequired[str],
    'phone': NotRequired[str],
    'state': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
    'zip': NotRequired[str],
}, total=False)

ModelHemmingsLabeledField = TypedDict('ModelHemmingsLabeledField', {
    'label': NotRequired[str],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHemmingsMuseumFilters = TypedDict('ModelHemmingsMuseumFilters', {
    'countries': NotRequired[list[ModelHemmingsFacet]],
    'makes': NotRequired[list[ModelHemmingsFacet]],
    'regions': NotRequired[list[ModelHemmingsFacet]],
    'states': NotRequired[list[ModelHemmingsFacet]],
}, total=False)

ModelHemmingsFacet = TypedDict('ModelHemmingsFacet', {
    'count': NotRequired[int],
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHemmingsMuseumsPage = TypedDict('ModelHemmingsMuseumsPage', {
    'has_more': NotRequired[bool],
    'museums': NotRequired[list[ModelHemmingsMuseumSummary]],
    'page': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelHemmingsMuseumSummary = TypedDict('ModelHemmingsMuseumSummary', {
    'description': NotRequired[str],
    'location': NotRequired[str],
    'museum_id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsMetroDirectory = TypedDict('ModelHemmingsMetroDirectory', {
    'regions': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelHemmingsFilters = TypedDict('ModelHemmingsFilters', {
    'browse_scopes': NotRequired[list[ModelHemmingsBrowseLink]],
    'categories': NotRequired[list[str]],
    'conditions': NotRequired[list[str]],
    'country_labels': NotRequired[dict[str, str]],
    'distance_miles': NotRequired[list[int]],
    'listing_types': NotRequired[list[str]],
    'navigation': NotRequired[dict[str, Any]],
    'page_sizes': NotRequired[list[int]],
    'seller_types': NotRequired[list[str]],
    'sorts': NotRequired[list[str]],
    'statuses': NotRequired[list[str]],
    'transmissions': NotRequired[list[str]],
    'years': NotRequired[list[int]],
}, total=False)

ModelHemmingsBrowseLink = TypedDict('ModelHemmingsBrowseLink', {
    'kind': NotRequired[str],
    'label': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsEvent = TypedDict('ModelHemmingsEvent', {
    'auction_id': NotRequired[int],
    'auction_url': NotRequired[str],
    'cost': NotRequired[str],
    'day': NotRequired[str],
    'description': NotRequired[str],
    'fields': NotRequired[list[ModelHemmingsLabeledField]],
    'listing_id': NotRequired[int],
    'location': NotRequired[str],
    'location_lines': NotRequired[list[str]],
    'month': NotRequired[str],
    'registration': NotRequired[ModelHemmingsEventRegistration],
    'schedule': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'weekday': NotRequired[str],
    'when': NotRequired[str],
}, total=False)

ModelHemmingsEventRegistration = TypedDict('ModelHemmingsEventRegistration', {
    'links': NotRequired[list[ModelHemmingsLink]],
    'text': NotRequired[str],
}, total=False)

ModelHemmingsLink = TypedDict('ModelHemmingsLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsEventFilters = TypedDict('ModelHemmingsEventFilters', {
    'categories': NotRequired[list[ModelHemmingsFacet]],
    'category_values': NotRequired[list[ModelHemmingsSortOption]],
    'default_sort': NotRequired[str],
    'region_values': NotRequired[list[str]],
    'regions': NotRequired[list[ModelHemmingsFacet]],
    'sorts': NotRequired[list[ModelHemmingsSortOption]],
    'states': NotRequired[list[ModelHemmingsFacet]],
}, total=False)

ModelHemmingsSortOption = TypedDict('ModelHemmingsSortOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHemmingsEventsPage = TypedDict('ModelHemmingsEventsPage', {
    'events': NotRequired[list[ModelHemmingsEventSummary]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'sort': NotRequired[str],
    'total_pages': NotRequired[int],
}, total=False)

ModelHemmingsEventSummary = TypedDict('ModelHemmingsEventSummary', {
    'category': NotRequired[str],
    'dates': NotRequired[str],
    'description': NotRequired[str],
    'group': NotRequired[str],
    'listing_id': NotRequired[int],
    'location': NotRequired[str],
    'start_date': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'weekday': NotRequired[str],
}, total=False)

ModelHemmingsDealerShowroom = TypedDict('ModelHemmingsDealerShowroom', {
    'featured': NotRequired[list[dict[str, Any]]],
    'spotlight': NotRequired[ModelHemmingsDealerSpotlight],
}, total=False)

ModelHemmingsDealerSpotlight = TypedDict('ModelHemmingsDealerSpotlight', {
    'dealer': NotRequired[ModelHemmingsBrowseLink],
    'listings': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelHemmingsDealerDirectory = TypedDict('ModelHemmingsDealerDirectory', {
    'dealers': NotRequired[list[dict[str, Any]]],
    'next_page': NotRequired[int],
    'order_by': NotRequired[str],
    'page': NotRequired[int],
    'previous_page': NotRequired[int],
    'sorts': NotRequired[list[ModelHemmingsDealerDirectorySort]],
}, total=False)

ModelHemmingsDealerDirectorySort = TypedDict('ModelHemmingsDealerDirectorySort', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHemmingsClub = TypedDict('ModelHemmingsClub', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'club_id': NotRequired[int],
    'contact': NotRequired[str],
    'country': NotRequired[str],
    'email': NotRequired[str],
    'fax': NotRequired[str],
    'fields': NotRequired[list[ModelHemmingsLabeledField]],
    'make': NotRequired[str],
    'members': NotRequired[int],
    'model': NotRequired[str],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'state': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
    'zip': NotRequired[str],
}, total=False)

ModelHemmingsClubsPage = TypedDict('ModelHemmingsClubsPage', {
    'clubs': NotRequired[list[ModelHemmingsClubSummary]],
    'has_more': NotRequired[bool],
    'order_by': NotRequired[str],
    'page': NotRequired[int],
    'sorts': NotRequired[list[ModelHemmingsSortOption]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelHemmingsClubSummary = TypedDict('ModelHemmingsClubSummary', {
    'city': NotRequired[str],
    'club_id': NotRequired[int],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'national': NotRequired[bool],
    'state': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsCatalogPage = TypedDict('ModelHemmingsCatalogPage', {
    'items': NotRequired[list[ModelHemmingsCatalogItem]],
    'source_url': NotRequired[str],
}, total=False)

ModelHemmingsCatalogItem = TypedDict('ModelHemmingsCatalogItem', {
    'make': NotRequired[str],
    'model': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelHemmingsPartnerAuction = TypedDict('ModelHemmingsPartnerAuction', {
    'auction_id': NotRequired[int],
    'auction_location': NotRequired[str],
    'countOfAds': NotRequired[int],
    'details': NotRequired[str],
    'event_id': NotRequired[int],
    'id': NotRequired[int],
    'listing_date': NotRequired[str],
    'listing_email': NotRequired[str],
    'listing_id': NotRequired[int],
    'listing_name': NotRequired[str],
    'listing_phone': NotRequired[str],
    'listing_time': NotRequired[str],
    'listing_url': NotRequired[str],
    'listings_url': NotRequired[str],
    'location': NotRequired[str],
    'location_city': NotRequired[str],
    'location_country': NotRequired[str],
    'location_state': NotRequired[str],
    'location_zip': NotRequired[str],
    'logo': NotRequired[str],
    'num_days': NotRequired[int],
    'sampleAds': NotRequired[list[dict[str, Any]]],
    'title': NotRequired[str],
}, total=False)

ModelHemmingsAuctionPage = TypedDict('ModelHemmingsAuctionPage', {
    'auction': NotRequired[str],
    'auction_status': NotRequired[ModelHemmingsAuctionStatus],
    'description': NotRequired[str],
    'image': NotRequired[str],
    'introduction': NotRequired[list[ModelHemmingsAuctionSection]],
    'sections': NotRequired[list[ModelHemmingsAuctionSection]],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'vehicle': NotRequired[dict[str, Any]],
}, total=False)

ModelHemmingsAuctionSection = TypedDict('ModelHemmingsAuctionSection', {
    'content_html': NotRequired[str],
    'details': NotRequired[list[str]],
    'heading': NotRequired[str],
    'images': NotRequired[list[dict[str, Any]]],
    'links': NotRequired[list[ModelHemmingsAuctionLink]],
}, total=False)

ModelHemmingsAuctionLink = TypedDict('ModelHemmingsAuctionLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHemmingsAuctionStatus = TypedDict('ModelHemmingsAuctionStatus', {
    'automobilia': NotRequired[int],
    'category': NotRequired[list[str]],
    'end_date': NotRequired[str],
    'has_reserve': NotRequired[bool],
    'is_sold': NotRequired[bool],
    'reserve_met': NotRequired[bool],
    'reserve_status': NotRequired[str],
    'sold_at': NotRequired[str],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

HemmingsAuctionResponse = Any
HemmingsAuctionParams = TypedDict('HemmingsAuctionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'auction': Required[str],
    'state': NotRequired[Literal['sold']],
}, total=False)

HemmingsPartnerAuctionsResponse = Any
HemmingsPartnerAuctionsParams = TypedDict('HemmingsPartnerAuctionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HemmingsSoldAuctionsResponse = Any
HemmingsSoldAuctionsParams = TypedDict('HemmingsSoldAuctionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HemmingsCatalogResponse = Any
HemmingsCatalogParams = TypedDict('HemmingsCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsClubsResponse = Any
HemmingsClubsParams = TypedDict('HemmingsClubsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'state': NotRequired[str],
    'club_name': NotRequired[str],
    'order_by': NotRequired[Literal['clubname', 'city']],
    'page': NotRequired[int],
}, total=False)

HemmingsClubResponse = Any
HemmingsClubParams = TypedDict('HemmingsClubParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'club_id': Required[str],
}, total=False)

HemmingsDealersResponse = Any
HemmingsDealersParams = TypedDict('HemmingsDealersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'order_by': NotRequired[Literal['title__asc', 'title__desc', 'inventory_count__desc', 'inventory_count__asc']],
}, total=False)

HemmingsDealersByLocationResponse = Any
HemmingsDealersByLocationParams = TypedDict('HemmingsDealersByLocationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'location': Required[str],
}, total=False)

HemmingsDealerShowroomResponse = Any
HemmingsDealerShowroomParams = TypedDict('HemmingsDealerShowroomParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HemmingsEventsResponse = Any
HemmingsEventsParams = TypedDict('HemmingsEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
    'sort': NotRequired[Literal['date', 'state']],
    'page': NotRequired[int],
}, total=False)

HemmingsEventsFiltersResponse = Any
HemmingsEventsFiltersParams = TypedDict('HemmingsEventsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
}, total=False)

HemmingsEventResponse = Any
HemmingsEventParams = TypedDict('HemmingsEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'listing_id': Required[str],
}, total=False)

HemmingsFiltersResponse = Any
HemmingsFiltersParams = TypedDict('HemmingsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsListingResponse = Any
HemmingsListingParams = TypedDict('HemmingsListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'listing': Required[str],
}, total=False)

HemmingsSearchResponse = Any
HemmingsSearchParams = TypedDict('HemmingsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'auction_id': NotRequired[int],
    'q': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'year': NotRequired[int],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'category': NotRequired[list[Literal['exotics', 'classics', 'muscle-cars', 'trucks-suv', 'motorcycles', 'performance-cars', 'restomods-customs']]],
    'transmission_type': NotRequired[list[Literal['auto', 'manual']]],
    'seller_type': NotRequired[list[Literal['private_seller', 'dealer']]],
    'condition': NotRequired[list[Literal['excellent', 'fair', 'good', 'mint', 'project']]],
    'listing_type': NotRequired[list[Literal['auction', 'hemmings_auctions_only', 'hemmings_auctions_no_reserve', 'hemmings_auctions_reserve_met', 'classified', 'make_offer']]],
    'listing_status': NotRequired[list[Literal['available', 'sold']]],
    'country': NotRequired[list[str]],
    'zip': NotRequired[str],
    'distance': NotRequired[Literal[10, 50, 100, 250, 500, 1500]],
    'images_only': NotRequired[bool],
    'prices_only': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'most_popular', 'newest', 'oldest', 'price_asc', 'price_desc', 'year_asc', 'year_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[30, 60, 90]],
}, total=False)

HemmingsSoldClassifiedsResponse = Any
HemmingsSoldClassifiedsParams = TypedDict('HemmingsSoldClassifiedsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HemmingsMetrosResponse = Any
HemmingsMetrosParams = TypedDict('HemmingsMetrosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HemmingsMuseumsResponse = Any
HemmingsMuseumsParams = TypedDict('HemmingsMuseumsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

HemmingsMuseumsFiltersResponse = Any
HemmingsMuseumsFiltersParams = TypedDict('HemmingsMuseumsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HemmingsMuseumResponse = Any
HemmingsMuseumParams = TypedDict('HemmingsMuseumParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'museum_id': Required[str],
}, total=False)

HemmingsPartsFiltersResponse = Any
HemmingsPartsFiltersParams = TypedDict('HemmingsPartsFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
}, total=False)

HemmingsPartResponse = Any
HemmingsPartParams = TypedDict('HemmingsPartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

HemmingsPartsResponse = Any
HemmingsPartsParams = TypedDict('HemmingsPartsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'date_new_to_old', 'date_old_to_new', 'price_low_to_high', 'price_high_to_low', 'price_shipping_low_to_high', 'price_shipping_high_to_low']],
    'page': NotRequired[int],
}, total=False)

HemmingsPriceGuideResponse = Any
HemmingsPriceGuideParams = TypedDict('HemmingsPriceGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[int],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsPriceGuideSelectorsResponse = Any
HemmingsPriceGuideSelectorsParams = TypedDict('HemmingsPriceGuideSelectorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'make': NotRequired[str],
}, total=False)

class HemmingsGroup:
    @overload
    def auction(self, **params: Unpack[HemmingsAuctionStreamParams]) -> BinaryIO: ...
    @overload
    def auction(self, **params: Unpack[HemmingsAuctionTextResponseParams]) -> str: ...
    @overload
    def auction(self, **params: Unpack[HemmingsAuctionDefaultParams]) -> HemmingsAuctionResponse: ...
    @overload
    def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsTextResponseParams]) -> str: ...
    @overload
    def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsDefaultParams]) -> HemmingsPartnerAuctionsResponse: ...
    @overload
    def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsTextResponseParams]) -> str: ...
    @overload
    def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsDefaultParams]) -> HemmingsSoldAuctionsResponse: ...
    @overload
    def catalog(self, **params: Unpack[HemmingsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[HemmingsCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[HemmingsCatalogDefaultParams]) -> HemmingsCatalogResponse: ...
    @overload
    def clubs(self, **params: Unpack[HemmingsClubsStreamParams]) -> BinaryIO: ...
    @overload
    def clubs(self, **params: Unpack[HemmingsClubsTextResponseParams]) -> str: ...
    @overload
    def clubs(self, **params: Unpack[HemmingsClubsDefaultParams]) -> HemmingsClubsResponse: ...
    @overload
    def club(self, **params: Unpack[HemmingsClubStreamParams]) -> BinaryIO: ...
    @overload
    def club(self, **params: Unpack[HemmingsClubTextResponseParams]) -> str: ...
    @overload
    def club(self, **params: Unpack[HemmingsClubDefaultParams]) -> HemmingsClubResponse: ...
    @overload
    def dealers(self, **params: Unpack[HemmingsDealersStreamParams]) -> BinaryIO: ...
    @overload
    def dealers(self, **params: Unpack[HemmingsDealersTextResponseParams]) -> str: ...
    @overload
    def dealers(self, **params: Unpack[HemmingsDealersDefaultParams]) -> HemmingsDealersResponse: ...
    @overload
    def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationStreamParams]) -> BinaryIO: ...
    @overload
    def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationTextResponseParams]) -> str: ...
    @overload
    def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationDefaultParams]) -> HemmingsDealersByLocationResponse: ...
    @overload
    def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomStreamParams]) -> BinaryIO: ...
    @overload
    def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomTextResponseParams]) -> str: ...
    @overload
    def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomDefaultParams]) -> HemmingsDealerShowroomResponse: ...
    @overload
    def events(self, **params: Unpack[HemmingsEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[HemmingsEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[HemmingsEventsDefaultParams]) -> HemmingsEventsResponse: ...
    @overload
    def events_filters(self, **params: Unpack[HemmingsEventsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def events_filters(self, **params: Unpack[HemmingsEventsFiltersTextResponseParams]) -> str: ...
    @overload
    def events_filters(self, **params: Unpack[HemmingsEventsFiltersDefaultParams]) -> HemmingsEventsFiltersResponse: ...
    @overload
    def event(self, **params: Unpack[HemmingsEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[HemmingsEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[HemmingsEventDefaultParams]) -> HemmingsEventResponse: ...
    @overload
    def filters(self, **params: Unpack[HemmingsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[HemmingsFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[HemmingsFiltersDefaultParams]) -> HemmingsFiltersResponse: ...
    @overload
    def listing(self, **params: Unpack[HemmingsListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[HemmingsListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[HemmingsListingDefaultParams]) -> HemmingsListingResponse: ...
    @overload
    def search(self, **params: Unpack[HemmingsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[HemmingsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[HemmingsSearchDefaultParams]) -> HemmingsSearchResponse: ...
    @overload
    def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsTextResponseParams]) -> str: ...
    @overload
    def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsDefaultParams]) -> HemmingsSoldClassifiedsResponse: ...
    @overload
    def metros(self, **params: Unpack[HemmingsMetrosStreamParams]) -> BinaryIO: ...
    @overload
    def metros(self, **params: Unpack[HemmingsMetrosTextResponseParams]) -> str: ...
    @overload
    def metros(self, **params: Unpack[HemmingsMetrosDefaultParams]) -> HemmingsMetrosResponse: ...
    @overload
    def museums(self, **params: Unpack[HemmingsMuseumsStreamParams]) -> BinaryIO: ...
    @overload
    def museums(self, **params: Unpack[HemmingsMuseumsTextResponseParams]) -> str: ...
    @overload
    def museums(self, **params: Unpack[HemmingsMuseumsDefaultParams]) -> HemmingsMuseumsResponse: ...
    @overload
    def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersTextResponseParams]) -> str: ...
    @overload
    def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersDefaultParams]) -> HemmingsMuseumsFiltersResponse: ...
    @overload
    def museum(self, **params: Unpack[HemmingsMuseumStreamParams]) -> BinaryIO: ...
    @overload
    def museum(self, **params: Unpack[HemmingsMuseumTextResponseParams]) -> str: ...
    @overload
    def museum(self, **params: Unpack[HemmingsMuseumDefaultParams]) -> HemmingsMuseumResponse: ...
    @overload
    def parts_filters(self, **params: Unpack[HemmingsPartsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def parts_filters(self, **params: Unpack[HemmingsPartsFiltersTextResponseParams]) -> str: ...
    @overload
    def parts_filters(self, **params: Unpack[HemmingsPartsFiltersDefaultParams]) -> HemmingsPartsFiltersResponse: ...
    @overload
    def part(self, **params: Unpack[HemmingsPartStreamParams]) -> BinaryIO: ...
    @overload
    def part(self, **params: Unpack[HemmingsPartTextResponseParams]) -> str: ...
    @overload
    def part(self, **params: Unpack[HemmingsPartDefaultParams]) -> HemmingsPartResponse: ...
    @overload
    def parts(self, **params: Unpack[HemmingsPartsStreamParams]) -> BinaryIO: ...
    @overload
    def parts(self, **params: Unpack[HemmingsPartsTextResponseParams]) -> str: ...
    @overload
    def parts(self, **params: Unpack[HemmingsPartsDefaultParams]) -> HemmingsPartsResponse: ...
    @overload
    def price_guide(self, **params: Unpack[HemmingsPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[HemmingsPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[HemmingsPriceGuideDefaultParams]) -> HemmingsPriceGuideResponse: ...
    @overload
    def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsTextResponseParams]) -> str: ...
    @overload
    def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsDefaultParams]) -> HemmingsPriceGuideSelectorsResponse: ...

OperationId = Literal[
    'hemmings-auction',
    'hemmings-partner-auctions',
    'hemmings-sold-auctions',
    'hemmings-catalog',
    'hemmings-clubs',
    'hemmings-club',
    'hemmings-dealers',
    'hemmings-dealers-by-location',
    'hemmings-dealer-showroom',
    'hemmings-events',
    'hemmings-events-filters',
    'hemmings-event',
    'hemmings-filters',
    'hemmings-listing',
    'hemmings-search',
    'hemmings-sold-classifieds',
    'hemmings-metros',
    'hemmings-museums',
    'hemmings-museums-filters',
    'hemmings-museum',
    'hemmings-parts-filters',
    'hemmings-part',
    'hemmings-parts',
    'hemmings-price-guide',
    'hemmings-price-guide-selectors',
]

class CrawloraClient:
    hemmings: HemmingsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-auction'],
        params: HemmingsAuctionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsAuctionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-partner-auctions'],
        params: HemmingsPartnerAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartnerAuctionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-sold-auctions'],
        params: HemmingsSoldAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsSoldAuctionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-catalog'],
        params: HemmingsCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-clubs'],
        params: HemmingsClubsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsClubsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-club'],
        params: HemmingsClubParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsClubResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-dealers'],
        params: HemmingsDealersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsDealersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-dealers-by-location'],
        params: HemmingsDealersByLocationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsDealersByLocationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-dealer-showroom'],
        params: HemmingsDealerShowroomParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsDealerShowroomResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-events'],
        params: HemmingsEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-events-filters'],
        params: HemmingsEventsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsEventsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-event'],
        params: HemmingsEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-filters'],
        params: HemmingsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-listing'],
        params: HemmingsListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-search'],
        params: HemmingsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-sold-classifieds'],
        params: HemmingsSoldClassifiedsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsSoldClassifiedsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-metros'],
        params: HemmingsMetrosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMetrosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-museums'],
        params: HemmingsMuseumsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMuseumsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-museums-filters'],
        params: HemmingsMuseumsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMuseumsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-museum'],
        params: HemmingsMuseumParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMuseumResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-parts-filters'],
        params: HemmingsPartsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartsFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-part'],
        params: HemmingsPartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-parts'],
        params: HemmingsPartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-price-guide'],
        params: HemmingsPriceGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPriceGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hemmings-price-guide-selectors'],
        params: HemmingsPriceGuideSelectorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPriceGuideSelectorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-auction'],
        params: HemmingsAuctionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsAuctionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-partner-auctions'],
        params: HemmingsPartnerAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartnerAuctionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-sold-auctions'],
        params: HemmingsSoldAuctionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsSoldAuctionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-catalog'],
        params: HemmingsCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-clubs'],
        params: HemmingsClubsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsClubsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-club'],
        params: HemmingsClubParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsClubResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-dealers'],
        params: HemmingsDealersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsDealersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-dealers-by-location'],
        params: HemmingsDealersByLocationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsDealersByLocationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-dealer-showroom'],
        params: HemmingsDealerShowroomParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsDealerShowroomResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-events'],
        params: HemmingsEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-events-filters'],
        params: HemmingsEventsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsEventsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-event'],
        params: HemmingsEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-filters'],
        params: HemmingsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-listing'],
        params: HemmingsListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-search'],
        params: HemmingsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-sold-classifieds'],
        params: HemmingsSoldClassifiedsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsSoldClassifiedsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-metros'],
        params: HemmingsMetrosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMetrosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-museums'],
        params: HemmingsMuseumsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMuseumsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-museums-filters'],
        params: HemmingsMuseumsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMuseumsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-museum'],
        params: HemmingsMuseumParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsMuseumResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-parts-filters'],
        params: HemmingsPartsFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartsFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-part'],
        params: HemmingsPartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-parts'],
        params: HemmingsPartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPartsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-price-guide'],
        params: HemmingsPriceGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPriceGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hemmings-price-guide-selectors'],
        params: HemmingsPriceGuideSelectorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HemmingsPriceGuideSelectorsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class HemmingsClient(CrawloraClient):
    def __enter__(self) -> HemmingsClient: ...
    @overload
    def auction(self, **params: Unpack[HemmingsAuctionStreamParams]) -> BinaryIO: ...
    @overload
    def auction(self, **params: Unpack[HemmingsAuctionTextResponseParams]) -> str: ...
    @overload
    def auction(self, **params: Unpack[HemmingsAuctionDefaultParams]) -> HemmingsAuctionResponse: ...
    @overload
    def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsTextResponseParams]) -> str: ...
    @overload
    def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsDefaultParams]) -> HemmingsPartnerAuctionsResponse: ...
    @overload
    def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsTextResponseParams]) -> str: ...
    @overload
    def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsDefaultParams]) -> HemmingsSoldAuctionsResponse: ...
    @overload
    def catalog(self, **params: Unpack[HemmingsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[HemmingsCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[HemmingsCatalogDefaultParams]) -> HemmingsCatalogResponse: ...
    @overload
    def clubs(self, **params: Unpack[HemmingsClubsStreamParams]) -> BinaryIO: ...
    @overload
    def clubs(self, **params: Unpack[HemmingsClubsTextResponseParams]) -> str: ...
    @overload
    def clubs(self, **params: Unpack[HemmingsClubsDefaultParams]) -> HemmingsClubsResponse: ...
    @overload
    def club(self, **params: Unpack[HemmingsClubStreamParams]) -> BinaryIO: ...
    @overload
    def club(self, **params: Unpack[HemmingsClubTextResponseParams]) -> str: ...
    @overload
    def club(self, **params: Unpack[HemmingsClubDefaultParams]) -> HemmingsClubResponse: ...
    @overload
    def dealers(self, **params: Unpack[HemmingsDealersStreamParams]) -> BinaryIO: ...
    @overload
    def dealers(self, **params: Unpack[HemmingsDealersTextResponseParams]) -> str: ...
    @overload
    def dealers(self, **params: Unpack[HemmingsDealersDefaultParams]) -> HemmingsDealersResponse: ...
    @overload
    def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationStreamParams]) -> BinaryIO: ...
    @overload
    def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationTextResponseParams]) -> str: ...
    @overload
    def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationDefaultParams]) -> HemmingsDealersByLocationResponse: ...
    @overload
    def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomStreamParams]) -> BinaryIO: ...
    @overload
    def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomTextResponseParams]) -> str: ...
    @overload
    def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomDefaultParams]) -> HemmingsDealerShowroomResponse: ...
    @overload
    def events(self, **params: Unpack[HemmingsEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[HemmingsEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[HemmingsEventsDefaultParams]) -> HemmingsEventsResponse: ...
    @overload
    def events_filters(self, **params: Unpack[HemmingsEventsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def events_filters(self, **params: Unpack[HemmingsEventsFiltersTextResponseParams]) -> str: ...
    @overload
    def events_filters(self, **params: Unpack[HemmingsEventsFiltersDefaultParams]) -> HemmingsEventsFiltersResponse: ...
    @overload
    def event(self, **params: Unpack[HemmingsEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[HemmingsEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[HemmingsEventDefaultParams]) -> HemmingsEventResponse: ...
    @overload
    def filters(self, **params: Unpack[HemmingsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[HemmingsFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[HemmingsFiltersDefaultParams]) -> HemmingsFiltersResponse: ...
    @overload
    def listing(self, **params: Unpack[HemmingsListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[HemmingsListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[HemmingsListingDefaultParams]) -> HemmingsListingResponse: ...
    @overload
    def search(self, **params: Unpack[HemmingsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[HemmingsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[HemmingsSearchDefaultParams]) -> HemmingsSearchResponse: ...
    @overload
    def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsTextResponseParams]) -> str: ...
    @overload
    def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsDefaultParams]) -> HemmingsSoldClassifiedsResponse: ...
    @overload
    def metros(self, **params: Unpack[HemmingsMetrosStreamParams]) -> BinaryIO: ...
    @overload
    def metros(self, **params: Unpack[HemmingsMetrosTextResponseParams]) -> str: ...
    @overload
    def metros(self, **params: Unpack[HemmingsMetrosDefaultParams]) -> HemmingsMetrosResponse: ...
    @overload
    def museums(self, **params: Unpack[HemmingsMuseumsStreamParams]) -> BinaryIO: ...
    @overload
    def museums(self, **params: Unpack[HemmingsMuseumsTextResponseParams]) -> str: ...
    @overload
    def museums(self, **params: Unpack[HemmingsMuseumsDefaultParams]) -> HemmingsMuseumsResponse: ...
    @overload
    def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersTextResponseParams]) -> str: ...
    @overload
    def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersDefaultParams]) -> HemmingsMuseumsFiltersResponse: ...
    @overload
    def museum(self, **params: Unpack[HemmingsMuseumStreamParams]) -> BinaryIO: ...
    @overload
    def museum(self, **params: Unpack[HemmingsMuseumTextResponseParams]) -> str: ...
    @overload
    def museum(self, **params: Unpack[HemmingsMuseumDefaultParams]) -> HemmingsMuseumResponse: ...
    @overload
    def parts_filters(self, **params: Unpack[HemmingsPartsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def parts_filters(self, **params: Unpack[HemmingsPartsFiltersTextResponseParams]) -> str: ...
    @overload
    def parts_filters(self, **params: Unpack[HemmingsPartsFiltersDefaultParams]) -> HemmingsPartsFiltersResponse: ...
    @overload
    def part(self, **params: Unpack[HemmingsPartStreamParams]) -> BinaryIO: ...
    @overload
    def part(self, **params: Unpack[HemmingsPartTextResponseParams]) -> str: ...
    @overload
    def part(self, **params: Unpack[HemmingsPartDefaultParams]) -> HemmingsPartResponse: ...
    @overload
    def parts(self, **params: Unpack[HemmingsPartsStreamParams]) -> BinaryIO: ...
    @overload
    def parts(self, **params: Unpack[HemmingsPartsTextResponseParams]) -> str: ...
    @overload
    def parts(self, **params: Unpack[HemmingsPartsDefaultParams]) -> HemmingsPartsResponse: ...
    @overload
    def price_guide(self, **params: Unpack[HemmingsPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[HemmingsPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[HemmingsPriceGuideDefaultParams]) -> HemmingsPriceGuideResponse: ...
    @overload
    def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsTextResponseParams]) -> str: ...
    @overload
    def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsDefaultParams]) -> HemmingsPriceGuideSelectorsResponse: ...

class AsyncHemmingsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncHemmingsClient: ...
    hemmings: _AsyncHemmingsGroup
    @overload
    async def auction(self, **params: Unpack[HemmingsAuctionStreamParams]) -> BinaryIO: ...
    @overload
    async def auction(self, **params: Unpack[HemmingsAuctionTextResponseParams]) -> str: ...
    @overload
    async def auction(self, **params: Unpack[HemmingsAuctionDefaultParams]) -> HemmingsAuctionResponse: ...
    @overload
    async def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsTextResponseParams]) -> str: ...
    @overload
    async def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsDefaultParams]) -> HemmingsPartnerAuctionsResponse: ...
    @overload
    async def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsTextResponseParams]) -> str: ...
    @overload
    async def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsDefaultParams]) -> HemmingsSoldAuctionsResponse: ...
    @overload
    async def catalog(self, **params: Unpack[HemmingsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[HemmingsCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[HemmingsCatalogDefaultParams]) -> HemmingsCatalogResponse: ...
    @overload
    async def clubs(self, **params: Unpack[HemmingsClubsStreamParams]) -> BinaryIO: ...
    @overload
    async def clubs(self, **params: Unpack[HemmingsClubsTextResponseParams]) -> str: ...
    @overload
    async def clubs(self, **params: Unpack[HemmingsClubsDefaultParams]) -> HemmingsClubsResponse: ...
    @overload
    async def club(self, **params: Unpack[HemmingsClubStreamParams]) -> BinaryIO: ...
    @overload
    async def club(self, **params: Unpack[HemmingsClubTextResponseParams]) -> str: ...
    @overload
    async def club(self, **params: Unpack[HemmingsClubDefaultParams]) -> HemmingsClubResponse: ...
    @overload
    async def dealers(self, **params: Unpack[HemmingsDealersStreamParams]) -> BinaryIO: ...
    @overload
    async def dealers(self, **params: Unpack[HemmingsDealersTextResponseParams]) -> str: ...
    @overload
    async def dealers(self, **params: Unpack[HemmingsDealersDefaultParams]) -> HemmingsDealersResponse: ...
    @overload
    async def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationStreamParams]) -> BinaryIO: ...
    @overload
    async def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationTextResponseParams]) -> str: ...
    @overload
    async def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationDefaultParams]) -> HemmingsDealersByLocationResponse: ...
    @overload
    async def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomStreamParams]) -> BinaryIO: ...
    @overload
    async def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomTextResponseParams]) -> str: ...
    @overload
    async def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomDefaultParams]) -> HemmingsDealerShowroomResponse: ...
    @overload
    async def events(self, **params: Unpack[HemmingsEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[HemmingsEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[HemmingsEventsDefaultParams]) -> HemmingsEventsResponse: ...
    @overload
    async def events_filters(self, **params: Unpack[HemmingsEventsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def events_filters(self, **params: Unpack[HemmingsEventsFiltersTextResponseParams]) -> str: ...
    @overload
    async def events_filters(self, **params: Unpack[HemmingsEventsFiltersDefaultParams]) -> HemmingsEventsFiltersResponse: ...
    @overload
    async def event(self, **params: Unpack[HemmingsEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[HemmingsEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[HemmingsEventDefaultParams]) -> HemmingsEventResponse: ...
    @overload
    async def filters(self, **params: Unpack[HemmingsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[HemmingsFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[HemmingsFiltersDefaultParams]) -> HemmingsFiltersResponse: ...
    @overload
    async def listing(self, **params: Unpack[HemmingsListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[HemmingsListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[HemmingsListingDefaultParams]) -> HemmingsListingResponse: ...
    @overload
    async def search(self, **params: Unpack[HemmingsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[HemmingsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[HemmingsSearchDefaultParams]) -> HemmingsSearchResponse: ...
    @overload
    async def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsTextResponseParams]) -> str: ...
    @overload
    async def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsDefaultParams]) -> HemmingsSoldClassifiedsResponse: ...
    @overload
    async def metros(self, **params: Unpack[HemmingsMetrosStreamParams]) -> BinaryIO: ...
    @overload
    async def metros(self, **params: Unpack[HemmingsMetrosTextResponseParams]) -> str: ...
    @overload
    async def metros(self, **params: Unpack[HemmingsMetrosDefaultParams]) -> HemmingsMetrosResponse: ...
    @overload
    async def museums(self, **params: Unpack[HemmingsMuseumsStreamParams]) -> BinaryIO: ...
    @overload
    async def museums(self, **params: Unpack[HemmingsMuseumsTextResponseParams]) -> str: ...
    @overload
    async def museums(self, **params: Unpack[HemmingsMuseumsDefaultParams]) -> HemmingsMuseumsResponse: ...
    @overload
    async def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersTextResponseParams]) -> str: ...
    @overload
    async def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersDefaultParams]) -> HemmingsMuseumsFiltersResponse: ...
    @overload
    async def museum(self, **params: Unpack[HemmingsMuseumStreamParams]) -> BinaryIO: ...
    @overload
    async def museum(self, **params: Unpack[HemmingsMuseumTextResponseParams]) -> str: ...
    @overload
    async def museum(self, **params: Unpack[HemmingsMuseumDefaultParams]) -> HemmingsMuseumResponse: ...
    @overload
    async def parts_filters(self, **params: Unpack[HemmingsPartsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def parts_filters(self, **params: Unpack[HemmingsPartsFiltersTextResponseParams]) -> str: ...
    @overload
    async def parts_filters(self, **params: Unpack[HemmingsPartsFiltersDefaultParams]) -> HemmingsPartsFiltersResponse: ...
    @overload
    async def part(self, **params: Unpack[HemmingsPartStreamParams]) -> BinaryIO: ...
    @overload
    async def part(self, **params: Unpack[HemmingsPartTextResponseParams]) -> str: ...
    @overload
    async def part(self, **params: Unpack[HemmingsPartDefaultParams]) -> HemmingsPartResponse: ...
    @overload
    async def parts(self, **params: Unpack[HemmingsPartsStreamParams]) -> BinaryIO: ...
    @overload
    async def parts(self, **params: Unpack[HemmingsPartsTextResponseParams]) -> str: ...
    @overload
    async def parts(self, **params: Unpack[HemmingsPartsDefaultParams]) -> HemmingsPartsResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[HemmingsPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[HemmingsPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[HemmingsPriceGuideDefaultParams]) -> HemmingsPriceGuideResponse: ...
    @overload
    async def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsTextResponseParams]) -> str: ...
    @overload
    async def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsDefaultParams]) -> HemmingsPriceGuideSelectorsResponse: ...

class _AsyncHemmingsGroup:
    @overload
    async def auction(self, **params: Unpack[HemmingsAuctionStreamParams]) -> BinaryIO: ...
    @overload
    async def auction(self, **params: Unpack[HemmingsAuctionTextResponseParams]) -> str: ...
    @overload
    async def auction(self, **params: Unpack[HemmingsAuctionDefaultParams]) -> HemmingsAuctionResponse: ...
    @overload
    async def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsTextResponseParams]) -> str: ...
    @overload
    async def partner_auctions(self, **params: Unpack[HemmingsPartnerAuctionsDefaultParams]) -> HemmingsPartnerAuctionsResponse: ...
    @overload
    async def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsTextResponseParams]) -> str: ...
    @overload
    async def sold_auctions(self, **params: Unpack[HemmingsSoldAuctionsDefaultParams]) -> HemmingsSoldAuctionsResponse: ...
    @overload
    async def catalog(self, **params: Unpack[HemmingsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[HemmingsCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[HemmingsCatalogDefaultParams]) -> HemmingsCatalogResponse: ...
    @overload
    async def clubs(self, **params: Unpack[HemmingsClubsStreamParams]) -> BinaryIO: ...
    @overload
    async def clubs(self, **params: Unpack[HemmingsClubsTextResponseParams]) -> str: ...
    @overload
    async def clubs(self, **params: Unpack[HemmingsClubsDefaultParams]) -> HemmingsClubsResponse: ...
    @overload
    async def club(self, **params: Unpack[HemmingsClubStreamParams]) -> BinaryIO: ...
    @overload
    async def club(self, **params: Unpack[HemmingsClubTextResponseParams]) -> str: ...
    @overload
    async def club(self, **params: Unpack[HemmingsClubDefaultParams]) -> HemmingsClubResponse: ...
    @overload
    async def dealers(self, **params: Unpack[HemmingsDealersStreamParams]) -> BinaryIO: ...
    @overload
    async def dealers(self, **params: Unpack[HemmingsDealersTextResponseParams]) -> str: ...
    @overload
    async def dealers(self, **params: Unpack[HemmingsDealersDefaultParams]) -> HemmingsDealersResponse: ...
    @overload
    async def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationStreamParams]) -> BinaryIO: ...
    @overload
    async def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationTextResponseParams]) -> str: ...
    @overload
    async def dealers_by_location(self, **params: Unpack[HemmingsDealersByLocationDefaultParams]) -> HemmingsDealersByLocationResponse: ...
    @overload
    async def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomStreamParams]) -> BinaryIO: ...
    @overload
    async def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomTextResponseParams]) -> str: ...
    @overload
    async def dealer_showroom(self, **params: Unpack[HemmingsDealerShowroomDefaultParams]) -> HemmingsDealerShowroomResponse: ...
    @overload
    async def events(self, **params: Unpack[HemmingsEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[HemmingsEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[HemmingsEventsDefaultParams]) -> HemmingsEventsResponse: ...
    @overload
    async def events_filters(self, **params: Unpack[HemmingsEventsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def events_filters(self, **params: Unpack[HemmingsEventsFiltersTextResponseParams]) -> str: ...
    @overload
    async def events_filters(self, **params: Unpack[HemmingsEventsFiltersDefaultParams]) -> HemmingsEventsFiltersResponse: ...
    @overload
    async def event(self, **params: Unpack[HemmingsEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[HemmingsEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[HemmingsEventDefaultParams]) -> HemmingsEventResponse: ...
    @overload
    async def filters(self, **params: Unpack[HemmingsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[HemmingsFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[HemmingsFiltersDefaultParams]) -> HemmingsFiltersResponse: ...
    @overload
    async def listing(self, **params: Unpack[HemmingsListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[HemmingsListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[HemmingsListingDefaultParams]) -> HemmingsListingResponse: ...
    @overload
    async def search(self, **params: Unpack[HemmingsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[HemmingsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[HemmingsSearchDefaultParams]) -> HemmingsSearchResponse: ...
    @overload
    async def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsTextResponseParams]) -> str: ...
    @overload
    async def sold_classifieds(self, **params: Unpack[HemmingsSoldClassifiedsDefaultParams]) -> HemmingsSoldClassifiedsResponse: ...
    @overload
    async def metros(self, **params: Unpack[HemmingsMetrosStreamParams]) -> BinaryIO: ...
    @overload
    async def metros(self, **params: Unpack[HemmingsMetrosTextResponseParams]) -> str: ...
    @overload
    async def metros(self, **params: Unpack[HemmingsMetrosDefaultParams]) -> HemmingsMetrosResponse: ...
    @overload
    async def museums(self, **params: Unpack[HemmingsMuseumsStreamParams]) -> BinaryIO: ...
    @overload
    async def museums(self, **params: Unpack[HemmingsMuseumsTextResponseParams]) -> str: ...
    @overload
    async def museums(self, **params: Unpack[HemmingsMuseumsDefaultParams]) -> HemmingsMuseumsResponse: ...
    @overload
    async def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersTextResponseParams]) -> str: ...
    @overload
    async def museums_filters(self, **params: Unpack[HemmingsMuseumsFiltersDefaultParams]) -> HemmingsMuseumsFiltersResponse: ...
    @overload
    async def museum(self, **params: Unpack[HemmingsMuseumStreamParams]) -> BinaryIO: ...
    @overload
    async def museum(self, **params: Unpack[HemmingsMuseumTextResponseParams]) -> str: ...
    @overload
    async def museum(self, **params: Unpack[HemmingsMuseumDefaultParams]) -> HemmingsMuseumResponse: ...
    @overload
    async def parts_filters(self, **params: Unpack[HemmingsPartsFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def parts_filters(self, **params: Unpack[HemmingsPartsFiltersTextResponseParams]) -> str: ...
    @overload
    async def parts_filters(self, **params: Unpack[HemmingsPartsFiltersDefaultParams]) -> HemmingsPartsFiltersResponse: ...
    @overload
    async def part(self, **params: Unpack[HemmingsPartStreamParams]) -> BinaryIO: ...
    @overload
    async def part(self, **params: Unpack[HemmingsPartTextResponseParams]) -> str: ...
    @overload
    async def part(self, **params: Unpack[HemmingsPartDefaultParams]) -> HemmingsPartResponse: ...
    @overload
    async def parts(self, **params: Unpack[HemmingsPartsStreamParams]) -> BinaryIO: ...
    @overload
    async def parts(self, **params: Unpack[HemmingsPartsTextResponseParams]) -> str: ...
    @overload
    async def parts(self, **params: Unpack[HemmingsPartsDefaultParams]) -> HemmingsPartsResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[HemmingsPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[HemmingsPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[HemmingsPriceGuideDefaultParams]) -> HemmingsPriceGuideResponse: ...
    @overload
    async def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsTextResponseParams]) -> str: ...
    @overload
    async def price_guide_selectors(self, **params: Unpack[HemmingsPriceGuideSelectorsDefaultParams]) -> HemmingsPriceGuideSelectorsResponse: ...

HemmingsAuctionDefaultParams = TypedDict('HemmingsAuctionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'auction': Required[str],
    'state': NotRequired[Literal['sold']],
}, total=False)

HemmingsAuctionTextResponseParams = TypedDict('HemmingsAuctionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'auction': Required[str],
    'state': NotRequired[Literal['sold']],
}, total=False)

HemmingsAuctionStreamParams = TypedDict('HemmingsAuctionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'auction': Required[str],
    'state': NotRequired[Literal['sold']],
}, total=False)

HemmingsPartnerAuctionsDefaultParams = TypedDict('HemmingsPartnerAuctionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HemmingsPartnerAuctionsTextResponseParams = TypedDict('HemmingsPartnerAuctionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HemmingsPartnerAuctionsStreamParams = TypedDict('HemmingsPartnerAuctionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HemmingsSoldAuctionsDefaultParams = TypedDict('HemmingsSoldAuctionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HemmingsSoldAuctionsTextResponseParams = TypedDict('HemmingsSoldAuctionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HemmingsSoldAuctionsStreamParams = TypedDict('HemmingsSoldAuctionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HemmingsCatalogDefaultParams = TypedDict('HemmingsCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsCatalogTextResponseParams = TypedDict('HemmingsCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsCatalogStreamParams = TypedDict('HemmingsCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsClubsDefaultParams = TypedDict('HemmingsClubsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'state': NotRequired[str],
    'club_name': NotRequired[str],
    'order_by': NotRequired[Literal['clubname', 'city']],
    'page': NotRequired[int],
}, total=False)

HemmingsClubsTextResponseParams = TypedDict('HemmingsClubsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'state': NotRequired[str],
    'club_name': NotRequired[str],
    'order_by': NotRequired[Literal['clubname', 'city']],
    'page': NotRequired[int],
}, total=False)

HemmingsClubsStreamParams = TypedDict('HemmingsClubsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'state': NotRequired[str],
    'club_name': NotRequired[str],
    'order_by': NotRequired[Literal['clubname', 'city']],
    'page': NotRequired[int],
}, total=False)

HemmingsClubDefaultParams = TypedDict('HemmingsClubDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'club_id': Required[str],
}, total=False)

HemmingsClubTextResponseParams = TypedDict('HemmingsClubTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'club_id': Required[str],
}, total=False)

HemmingsClubStreamParams = TypedDict('HemmingsClubStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'club_id': Required[str],
}, total=False)

HemmingsDealersDefaultParams = TypedDict('HemmingsDealersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'order_by': NotRequired[Literal['title__asc', 'title__desc', 'inventory_count__desc', 'inventory_count__asc']],
}, total=False)

HemmingsDealersTextResponseParams = TypedDict('HemmingsDealersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'order_by': NotRequired[Literal['title__asc', 'title__desc', 'inventory_count__desc', 'inventory_count__asc']],
}, total=False)

HemmingsDealersStreamParams = TypedDict('HemmingsDealersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'order_by': NotRequired[Literal['title__asc', 'title__desc', 'inventory_count__desc', 'inventory_count__asc']],
}, total=False)

HemmingsDealersByLocationDefaultParams = TypedDict('HemmingsDealersByLocationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'location': Required[str],
}, total=False)

HemmingsDealersByLocationTextResponseParams = TypedDict('HemmingsDealersByLocationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'location': Required[str],
}, total=False)

HemmingsDealersByLocationStreamParams = TypedDict('HemmingsDealersByLocationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'location': Required[str],
}, total=False)

HemmingsDealerShowroomDefaultParams = TypedDict('HemmingsDealerShowroomDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HemmingsDealerShowroomTextResponseParams = TypedDict('HemmingsDealerShowroomTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HemmingsDealerShowroomStreamParams = TypedDict('HemmingsDealerShowroomStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HemmingsEventsDefaultParams = TypedDict('HemmingsEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
    'sort': NotRequired[Literal['date', 'state']],
    'page': NotRequired[int],
}, total=False)

HemmingsEventsTextResponseParams = TypedDict('HemmingsEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
    'sort': NotRequired[Literal['date', 'state']],
    'page': NotRequired[int],
}, total=False)

HemmingsEventsStreamParams = TypedDict('HemmingsEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
    'sort': NotRequired[Literal['date', 'state']],
    'page': NotRequired[int],
}, total=False)

HemmingsEventsFiltersDefaultParams = TypedDict('HemmingsEventsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
}, total=False)

HemmingsEventsFiltersTextResponseParams = TypedDict('HemmingsEventsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
}, total=False)

HemmingsEventsFiltersStreamParams = TypedDict('HemmingsEventsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'category': NotRequired[Literal['auction', 'car show', 'convention', 'flea market', 'other', 'swap meet', 'toy show', 'truck show']],
    'state': NotRequired[str],
    'region': NotRequired[Literal['Mid-Atlantic', 'Midwest', 'New England', 'South', 'Southwest', 'West']],
}, total=False)

HemmingsEventDefaultParams = TypedDict('HemmingsEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'listing_id': Required[str],
}, total=False)

HemmingsEventTextResponseParams = TypedDict('HemmingsEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'listing_id': Required[str],
}, total=False)

HemmingsEventStreamParams = TypedDict('HemmingsEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'listing_id': Required[str],
}, total=False)

HemmingsFiltersDefaultParams = TypedDict('HemmingsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsFiltersTextResponseParams = TypedDict('HemmingsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsFiltersStreamParams = TypedDict('HemmingsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsListingDefaultParams = TypedDict('HemmingsListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'listing': Required[str],
}, total=False)

HemmingsListingTextResponseParams = TypedDict('HemmingsListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'listing': Required[str],
}, total=False)

HemmingsListingStreamParams = TypedDict('HemmingsListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'listing': Required[str],
}, total=False)

HemmingsSearchDefaultParams = TypedDict('HemmingsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'auction_id': NotRequired[int],
    'q': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'year': NotRequired[int],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'category': NotRequired[list[Literal['exotics', 'classics', 'muscle-cars', 'trucks-suv', 'motorcycles', 'performance-cars', 'restomods-customs']]],
    'transmission_type': NotRequired[list[Literal['auto', 'manual']]],
    'seller_type': NotRequired[list[Literal['private_seller', 'dealer']]],
    'condition': NotRequired[list[Literal['excellent', 'fair', 'good', 'mint', 'project']]],
    'listing_type': NotRequired[list[Literal['auction', 'hemmings_auctions_only', 'hemmings_auctions_no_reserve', 'hemmings_auctions_reserve_met', 'classified', 'make_offer']]],
    'listing_status': NotRequired[list[Literal['available', 'sold']]],
    'country': NotRequired[list[str]],
    'zip': NotRequired[str],
    'distance': NotRequired[Literal[10, 50, 100, 250, 500, 1500]],
    'images_only': NotRequired[bool],
    'prices_only': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'most_popular', 'newest', 'oldest', 'price_asc', 'price_desc', 'year_asc', 'year_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[30, 60, 90]],
}, total=False)

HemmingsSearchTextResponseParams = TypedDict('HemmingsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'auction_id': NotRequired[int],
    'q': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'year': NotRequired[int],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'category': NotRequired[list[Literal['exotics', 'classics', 'muscle-cars', 'trucks-suv', 'motorcycles', 'performance-cars', 'restomods-customs']]],
    'transmission_type': NotRequired[list[Literal['auto', 'manual']]],
    'seller_type': NotRequired[list[Literal['private_seller', 'dealer']]],
    'condition': NotRequired[list[Literal['excellent', 'fair', 'good', 'mint', 'project']]],
    'listing_type': NotRequired[list[Literal['auction', 'hemmings_auctions_only', 'hemmings_auctions_no_reserve', 'hemmings_auctions_reserve_met', 'classified', 'make_offer']]],
    'listing_status': NotRequired[list[Literal['available', 'sold']]],
    'country': NotRequired[list[str]],
    'zip': NotRequired[str],
    'distance': NotRequired[Literal[10, 50, 100, 250, 500, 1500]],
    'images_only': NotRequired[bool],
    'prices_only': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'most_popular', 'newest', 'oldest', 'price_asc', 'price_desc', 'year_asc', 'year_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[30, 60, 90]],
}, total=False)

HemmingsSearchStreamParams = TypedDict('HemmingsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'metro': NotRequired[str],
    'browse_category': NotRequired[str],
    'dealer': NotRequired[str],
    'auction_id': NotRequired[int],
    'q': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'year': NotRequired[int],
    'min_year': NotRequired[int],
    'max_year': NotRequired[int],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'category': NotRequired[list[Literal['exotics', 'classics', 'muscle-cars', 'trucks-suv', 'motorcycles', 'performance-cars', 'restomods-customs']]],
    'transmission_type': NotRequired[list[Literal['auto', 'manual']]],
    'seller_type': NotRequired[list[Literal['private_seller', 'dealer']]],
    'condition': NotRequired[list[Literal['excellent', 'fair', 'good', 'mint', 'project']]],
    'listing_type': NotRequired[list[Literal['auction', 'hemmings_auctions_only', 'hemmings_auctions_no_reserve', 'hemmings_auctions_reserve_met', 'classified', 'make_offer']]],
    'listing_status': NotRequired[list[Literal['available', 'sold']]],
    'country': NotRequired[list[str]],
    'zip': NotRequired[str],
    'distance': NotRequired[Literal[10, 50, 100, 250, 500, 1500]],
    'images_only': NotRequired[bool],
    'prices_only': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'most_popular', 'newest', 'oldest', 'price_asc', 'price_desc', 'year_asc', 'year_desc']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[30, 60, 90]],
}, total=False)

HemmingsSoldClassifiedsDefaultParams = TypedDict('HemmingsSoldClassifiedsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HemmingsSoldClassifiedsTextResponseParams = TypedDict('HemmingsSoldClassifiedsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HemmingsSoldClassifiedsStreamParams = TypedDict('HemmingsSoldClassifiedsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HemmingsMetrosDefaultParams = TypedDict('HemmingsMetrosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HemmingsMetrosTextResponseParams = TypedDict('HemmingsMetrosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HemmingsMetrosStreamParams = TypedDict('HemmingsMetrosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HemmingsMuseumsDefaultParams = TypedDict('HemmingsMuseumsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

HemmingsMuseumsTextResponseParams = TypedDict('HemmingsMuseumsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

HemmingsMuseumsStreamParams = TypedDict('HemmingsMuseumsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

HemmingsMuseumsFiltersDefaultParams = TypedDict('HemmingsMuseumsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HemmingsMuseumsFiltersTextResponseParams = TypedDict('HemmingsMuseumsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HemmingsMuseumsFiltersStreamParams = TypedDict('HemmingsMuseumsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': NotRequired[str],
    'name': NotRequired[str],
    'make': NotRequired[str],
    'state': NotRequired[str],
    'country': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HemmingsMuseumDefaultParams = TypedDict('HemmingsMuseumDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'museum_id': Required[str],
}, total=False)

HemmingsMuseumTextResponseParams = TypedDict('HemmingsMuseumTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'museum_id': Required[str],
}, total=False)

HemmingsMuseumStreamParams = TypedDict('HemmingsMuseumStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'museum_id': Required[str],
}, total=False)

HemmingsPartsFiltersDefaultParams = TypedDict('HemmingsPartsFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
}, total=False)

HemmingsPartsFiltersTextResponseParams = TypedDict('HemmingsPartsFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
}, total=False)

HemmingsPartsFiltersStreamParams = TypedDict('HemmingsPartsFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
}, total=False)

HemmingsPartDefaultParams = TypedDict('HemmingsPartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

HemmingsPartTextResponseParams = TypedDict('HemmingsPartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

HemmingsPartStreamParams = TypedDict('HemmingsPartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

HemmingsPartsDefaultParams = TypedDict('HemmingsPartsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'date_new_to_old', 'date_old_to_new', 'price_low_to_high', 'price_high_to_low', 'price_shipping_low_to_high', 'price_shipping_high_to_low']],
    'page': NotRequired[int],
}, total=False)

HemmingsPartsTextResponseParams = TypedDict('HemmingsPartsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'date_new_to_old', 'date_old_to_new', 'price_low_to_high', 'price_high_to_low', 'price_shipping_low_to_high', 'price_shipping_high_to_low']],
    'page': NotRequired[int],
}, total=False)

HemmingsPartsStreamParams = TypedDict('HemmingsPartsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'sub_category': NotRequired[str],
    'make': NotRequired[str],
    'model': NotRequired[str],
    'listing_seller_id': NotRequired[str],
    'seller_type': NotRequired[Literal['dealer', 'private_seller']],
    'condition': NotRequired[Literal['New', 'New Old Stock', 'Refurbished', 'Used']],
    'is_buynow': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'date_new_to_old', 'date_old_to_new', 'price_low_to_high', 'price_high_to_low', 'price_shipping_low_to_high', 'price_shipping_high_to_low']],
    'page': NotRequired[int],
}, total=False)

HemmingsPriceGuideDefaultParams = TypedDict('HemmingsPriceGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[int],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsPriceGuideTextResponseParams = TypedDict('HemmingsPriceGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[int],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsPriceGuideStreamParams = TypedDict('HemmingsPriceGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[int],
    'make': NotRequired[str],
    'model': NotRequired[str],
}, total=False)

HemmingsPriceGuideSelectorsDefaultParams = TypedDict('HemmingsPriceGuideSelectorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'make': NotRequired[str],
}, total=False)

HemmingsPriceGuideSelectorsTextResponseParams = TypedDict('HemmingsPriceGuideSelectorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'make': NotRequired[str],
}, total=False)

HemmingsPriceGuideSelectorsStreamParams = TypedDict('HemmingsPriceGuideSelectorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'make': NotRequired[str],
}, total=False)
