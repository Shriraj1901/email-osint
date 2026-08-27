"""
Base classes shared by every site-checking module.

Each module implements a `check(email, client)` coroutine/function that
returns a `Result` describing whether the email appears to be
registered on that service.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class Status(str, Enum):
    FOUND = "found"           # email is registered on the service
    NOT_FOUND = "not_found"   # email is not registered
    UNKNOWN = "unknown"       # inconclusive (rate-limited, changed API, etc.)
    ERROR = "error"           # request failed


@dataclass
class Result:
    service: str
    status: Status
    detail: Optional[str] = None

    def __str__(self) -> str:
        symbol = {
            Status.FOUND: "[+]",
            Status.NOT_FOUND: "[-]",
            Status.UNKNOWN: "[?]",
            Status.ERROR: "[!]",
        }[self.status]
        base = f"{symbol} {self.service}: {self.status.value}"
        if self.detail:
            base += f" ({self.detail})"
        return base


class BaseModule:
    """Subclass this for every new service checker."""

    name: str = "base"
    # Timeout applied to outbound requests for this module
    timeout: float = 8.0

    async def check(self, email: str, client) -> Result:
        raise NotImplementedError("Each module must implement check()")
