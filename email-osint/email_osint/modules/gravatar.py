"""
Gravatar module.

Gravatar exposes a public, documented endpoint that returns 200 if an
avatar exists for the MD5 hash of an email, and 404 otherwise. This is
an intentionally public API (no ToS issue), so it's a good first,
safe example module to build the framework around.
"""

import hashlib

from ..base import BaseModule, Result, Status

GRAVATAR_URL = "https://www.gravatar.com/avatar/{md5}?d=404"


class GravatarModule(BaseModule):
    name = "gravatar"

    async def check(self, email: str, client) -> Result:
        email_hash = hashlib.md5(email.strip().lower().encode()).hexdigest()
        url = GRAVATAR_URL.format(md5=email_hash)
        try:
            resp = await client.get(url, timeout=self.timeout)
        except Exception as exc:  # network error, timeout, etc.
            return Result(self.name, Status.ERROR, str(exc))

        if resp.status_code == 200:
            return Result(self.name, Status.FOUND, "avatar exists")
        if resp.status_code == 404:
            return Result(self.name, Status.NOT_FOUND)
        return Result(self.name, Status.UNKNOWN, f"HTTP {resp.status_code}")
