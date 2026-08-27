"""
Core runner: fans an email out to every registered module concurrently
and collects results.
"""

import asyncio
from typing import List

import httpx

from .base import Result
from .modules import ALL_MODULES


async def run_checks(email: str, modules=None, max_concurrency: int = 20) -> List[Result]:
    """
    Runs every module's check() concurrently, but capped by a
    semaphore — firing 120+ requests at once tends to trip rate
    limits and makes individual failures harder to diagnose.
    """
    modules = modules if modules is not None else ALL_MODULES
    semaphore = asyncio.Semaphore(max_concurrency)

    headers = {
        "User-Agent": "Mozilla/5.0 (email-osint/0.1.0)",
    }

    async def _bounded_check(module):
        async with semaphore:
            return await module.check(email, client)

    async with httpx.AsyncClient(headers=headers, follow_redirects=True) as client:
        tasks = [_bounded_check(module) for module in modules]
        results = await asyncio.gather(*tasks, return_exceptions=False)
    return results


def run_checks_sync(email: str, modules=None) -> List[Result]:
    return asyncio.run(run_checks(email, modules))
