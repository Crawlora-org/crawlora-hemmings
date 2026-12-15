"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class HemmingsClient(CrawloraClient):
    """Synchronous Hemmings API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-hemmings-python/0.1.0')
        super().__init__(*args, **kwargs)

    def auction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-auction', params, response_type=response_type, timeout=timeout, headers=headers)

    def partner_auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-partner-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    def sold_auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-sold-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    def catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def clubs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-clubs', params, response_type=response_type, timeout=timeout, headers=headers)

    def club(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-club', params, response_type=response_type, timeout=timeout, headers=headers)

    def dealers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-dealers', params, response_type=response_type, timeout=timeout, headers=headers)

    def dealers_by_location(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-dealers-by-location', params, response_type=response_type, timeout=timeout, headers=headers)

    def dealer_showroom(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-dealer-showroom', params, response_type=response_type, timeout=timeout, headers=headers)

    def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def events_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-events-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sold_classifieds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-sold-classifieds', params, response_type=response_type, timeout=timeout, headers=headers)

    def metros(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-metros', params, response_type=response_type, timeout=timeout, headers=headers)

    def museums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-museums', params, response_type=response_type, timeout=timeout, headers=headers)

    def museums_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-museums-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def museum(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-museum', params, response_type=response_type, timeout=timeout, headers=headers)

    def parts_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-parts-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def part(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-part', params, response_type=response_type, timeout=timeout, headers=headers)

    def parts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-parts', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-price-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide_selectors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('hemmings-price-guide-selectors', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncHemmingsClient(AsyncCrawloraClient):
    """Asynchronous Hemmings API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-hemmings-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def auction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-auction', params, response_type=response_type, timeout=timeout, headers=headers)

    async def partner_auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-partner-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sold_auctions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-sold-auctions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def clubs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-clubs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def club(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-club', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dealers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-dealers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dealers_by_location(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-dealers-by-location', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dealer_showroom(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-dealer-showroom', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-events-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sold_classifieds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-sold-classifieds', params, response_type=response_type, timeout=timeout, headers=headers)

    async def metros(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-metros', params, response_type=response_type, timeout=timeout, headers=headers)

    async def museums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-museums', params, response_type=response_type, timeout=timeout, headers=headers)

    async def museums_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-museums-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def museum(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-museum', params, response_type=response_type, timeout=timeout, headers=headers)

    async def parts_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-parts-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def part(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-part', params, response_type=response_type, timeout=timeout, headers=headers)

    async def parts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-parts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-price-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide_selectors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('hemmings-price-guide-selectors', params, response_type=response_type, timeout=timeout, headers=headers)
