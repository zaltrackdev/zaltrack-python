"""Official Python SDK for the ZalTrack API."""

from ._endpoints import ENDPOINTS
from ._version import __version__
from .client import (
    DEFAULT_BASE_URL,
    DEFAULT_CONCURRENCY,
    DEFAULT_RETRY_DELAY,
    DEFAULT_TIMEOUT,
    MAX_RETRIES,
    RETRY_BACKOFF_FACTOR,
    AsyncZalTrackClient,
    ZalTrackClient,
)
from .errors import (
    ZalTrackAPIError,
    ZalTrackConfigurationError,
    ZalTrackError,
    ZalTrackResponseDecodingError,
    ZalTrackSerializationError,
    ZalTrackTransportError,
)
from .models import (
    APIResponse,
    BatchResult,
    BinaryResponse,
    EndpointDefinition,
    HTTPMethod,
    JsonResponse,
    RawResponse,
    RequestOptions,
)

__all__ = [
    "APIResponse",
    "AsyncZalTrackClient",
    "BatchResult",
    "BinaryResponse",
    "DEFAULT_BASE_URL",
    "DEFAULT_CONCURRENCY",
    "DEFAULT_RETRY_DELAY",
    "DEFAULT_TIMEOUT",
    "MAX_RETRIES",
    "RETRY_BACKOFF_FACTOR",
    "ENDPOINTS",
    "EndpointDefinition",
    "HTTPMethod",
    "JsonResponse",
    "RawResponse",
    "RequestOptions",
    "ZalTrackAPIError",
    "ZalTrackClient",
    "ZalTrackConfigurationError",
    "ZalTrackError",
    "ZalTrackResponseDecodingError",
    "ZalTrackSerializationError",
    "ZalTrackTransportError",
    "__version__",
]
