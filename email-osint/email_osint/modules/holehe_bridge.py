"""
Bridge module: wraps holehe's ~120 individual service checkers so they
plug into THIS project's BaseModule / Result / Status interface.

Why wrap instead of reimplement:
Each platform's "is this email registered" signal is a different
undocumented quirk of that platform's signup/password-reset flow, and
those quirks change whenever the platform updates its frontend.
`holehe` (https://github.com/megadose/holehe, MIT licensed) already
maintains ~120 of these checks. Rather than hand-copying and
re-maintaining every one inside this repo, we import holehe's modules
directly and translate their output into our Result/Status shape —
so the CLI, tests, and architecture stay fully "this project", while
the actual per-platform logic stays centrally maintained upstream.

Install requirement:
    pip install holehe
"""

import importlib
import pkgutil
from typing import List

from ..base import BaseModule, Result, Status

try:
    import holehe.modules as _holehe_modules
    HOLEHE_AVAILABLE = True
except ImportError:
    HOLEHE_AVAILABLE = False


def _discover_holehe_checkers():
    """
    Walk holehe.modules.<category>.<service> and return a dict of
    {service_name: async_check_function}.
    """
    checkers = {}
    if not HOLEHE_AVAILABLE:
        return checkers

    for _, category_name, is_pkg in pkgutil.iter_modules(_holehe_modules.__path__):
        if not is_pkg:
            continue
        category_mod = importlib.import_module(f"holehe.modules.{category_name}")
        for _, service_name, _ in pkgutil.iter_modules(category_mod.__path__):
            try:
                service_mod = importlib.import_module(
                    f"holehe.modules.{category_name}.{service_name}"
                )
                func = getattr(service_mod, service_name, None)
                if func is not None:
                    checkers[service_name] = func
            except Exception:
                # Skip modules that fail to import (missing optional deps, etc.)
                continue
    return checkers


class HoleheModule(BaseModule):
    """
    One instance of this class wraps ONE holehe service checker,
    so it shows up in results exactly like a native module would.
    """

    def __init__(self, service_name: str, checker_func):
        self.name = service_name
        self._checker_func = checker_func

    async def check(self, email: str, client) -> Result:
        out: List[dict] = []
        try:
            await self._checker_func(email, client, out)
        except Exception as exc:
            return Result(self.name, Status.ERROR, str(exc))

        if not out:
            return Result(self.name, Status.UNKNOWN, "no response captured")

        entry = out[0]
        if entry.get("rateLimit"):
            return Result(self.name, Status.UNKNOWN, "rate limited")
        if entry.get("exists"):
            return Result(self.name, Status.FOUND)
        return Result(self.name, Status.NOT_FOUND)


def build_holehe_modules() -> List[HoleheModule]:
    """Returns one HoleheModule instance per discovered holehe service."""
    checkers = _discover_holehe_checkers()
    return [HoleheModule(name, func) for name, func in sorted(checkers.items())]
