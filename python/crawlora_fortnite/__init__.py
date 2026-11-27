"""Typed Fortnite client for the Crawlora hosted API."""

from .platform import FortniteClient, AsyncFortniteClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FortniteClient
AsyncClient = AsyncFortniteClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Fortnite'
PLATFORM = 'fortnite'
CONTRACT_REVISION = 'sha256:ddbeb65ba6ab0ea76b3f829bf8a5e3649f6ac5c00c2227dccf92b7ce032c48bd'

__all__ = [
    "FortniteClient", "AsyncFortniteClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
