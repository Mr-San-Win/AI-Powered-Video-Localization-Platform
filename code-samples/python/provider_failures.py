# SPDX-License-Identifier: MIT
"""Adapted provider-neutral failure policy. No provider SDK, HTTP or AI calls."""
from dataclasses import dataclass
import ssl
from typing import Callable, TypeVar

T = TypeVar("T")


class HttpFailure(Exception):
    def __init__(self, status: int):
        if type(status) is not int or not 100 <= status <= 599:
            raise ValueError("Invalid HTTP status")
        self.status = status
        super().__init__("Provider returned an unsuccessful status")


class RemoteInterruption(Exception):
    """Adapter may map an explicitly transient protocol/read/write failure here."""


class RequestConstructionError(Exception):
    """A deterministic caller/configuration problem, not a transient outage."""


class ProviderRequestFailed(RuntimeError):
    """Fixed outward error; preserve the internal exception through chaining."""


@dataclass(frozen=True)
class Failure:
    category: str
    retryable: bool
    status: int | None = None

    def diagnostic(self) -> dict:
        # No exception message, request/response body, URL or headers.
        return {"category": self.category, "retryable": self.retryable, "status": self.status}


def classify(error: Exception) -> Failure:
    chain = []
    seen = set()
    current = error
    while current is not None and id(current) not in seen:
        seen.add(id(current))
        chain.append(current)
        current = current.__cause__
    # A TLS trust/configuration failure is not repaired by repeated requests.
    if any(isinstance(item, ssl.SSLError) for item in chain):
        return Failure("tls_configuration", False)
    for item in chain:
        if isinstance(item, RequestConstructionError):
            return Failure("request_configuration", False)
        if isinstance(item, HttpFailure):
            return Failure("http_status", item.status in {408, 429} or 500 <= item.status <= 599,
                           item.status)
        if isinstance(item, TimeoutError):
            return Failure("timeout", True)
        if isinstance(item, ConnectionError):
            return Failure("connection", True)
        if isinstance(item, RemoteInterruption):
            return Failure("transport_interruption", True)
    return Failure("application_or_response_validation", False)


def retry_call(operation: Callable[[], T], *, max_attempts: int,
               sleep: Callable[[float], None]) -> T:
    """Example retry policy; delays/limits are not the private production configuration."""
    if type(max_attempts) is not int or max_attempts < 1:
        raise ValueError("max_attempts must be a positive integer")
    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except Exception as error:
            failure = classify(error)
            if not failure.retryable or attempt == max_attempts:
                raise ProviderRequestFailed("Provider request failed.") from error
            sleep(float(2 ** min(attempt - 1, 3)))
    raise AssertionError("Retry loop exhausted without an outcome")
