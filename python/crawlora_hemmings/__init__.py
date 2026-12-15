"""Typed Hemmings client for the Crawlora hosted API."""

from .platform import HemmingsClient, AsyncHemmingsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = HemmingsClient
AsyncClient = AsyncHemmingsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Hemmings'
PLATFORM = 'hemmings'
CONTRACT_REVISION = 'sha256:f8363baae1e47930a803eb64303c4173ab16a733c7f131c0a7f22e42b7cc0c1f'

__all__ = [
    "HemmingsClient", "AsyncHemmingsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
