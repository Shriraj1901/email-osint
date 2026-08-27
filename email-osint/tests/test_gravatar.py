import hashlib

import httpx
import pytest
import respx

from email_osint.base import Status
from email_osint.modules.gravatar import GravatarModule


@pytest.mark.asyncio
@respx.mock
async def test_gravatar_found():
    email = "someone@example.com"
    email_hash = hashlib.md5(email.encode()).hexdigest()
    respx.get(f"https://www.gravatar.com/avatar/{email_hash}?d=404").mock(
        return_value=httpx.Response(200)
    )

    async with httpx.AsyncClient() as client:
        result = await GravatarModule().check(email, client)

    assert result.status == Status.FOUND


@pytest.mark.asyncio
@respx.mock
async def test_gravatar_not_found():
    email = "nobody@example.com"
    email_hash = hashlib.md5(email.encode()).hexdigest()
    respx.get(f"https://www.gravatar.com/avatar/{email_hash}?d=404").mock(
        return_value=httpx.Response(404)
    )

    async with httpx.AsyncClient() as client:
        result = await GravatarModule().check(email, client)

    assert result.status == Status.NOT_FOUND
