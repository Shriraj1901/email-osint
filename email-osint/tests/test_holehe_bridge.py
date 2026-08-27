import pytest

from email_osint.base import Status
from email_osint.modules.holehe_bridge import HoleheModule


async def _fake_checker_found(email, client, out):
    out.append({"name": "fake", "exists": True, "rateLimit": False})


async def _fake_checker_not_found(email, client, out):
    out.append({"name": "fake", "exists": False, "rateLimit": False})


async def _fake_checker_rate_limited(email, client, out):
    out.append({"name": "fake", "exists": False, "rateLimit": True})


async def _fake_checker_raises(email, client, out):
    raise RuntimeError("boom")


@pytest.mark.asyncio
async def test_holehe_bridge_found():
    module = HoleheModule("fake", _fake_checker_found)
    result = await module.check("test@example.com", client=None)
    assert result.status == Status.FOUND


@pytest.mark.asyncio
async def test_holehe_bridge_not_found():
    module = HoleheModule("fake", _fake_checker_not_found)
    result = await module.check("test@example.com", client=None)
    assert result.status == Status.NOT_FOUND


@pytest.mark.asyncio
async def test_holehe_bridge_rate_limited():
    module = HoleheModule("fake", _fake_checker_rate_limited)
    result = await module.check("test@example.com", client=None)
    assert result.status == Status.UNKNOWN


@pytest.mark.asyncio
async def test_holehe_bridge_handles_exceptions():
    module = HoleheModule("fake", _fake_checker_raises)
    result = await module.check("test@example.com", client=None)
    assert result.status == Status.ERROR
