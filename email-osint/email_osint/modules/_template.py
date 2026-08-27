"""
Template for a new module.

Copy this file, rename the class/module, and register it in
`email_osint/modules/__init__.py`.

Before adding a module for a specific platform:
  1. Check that platform's Terms of Service / API policy.
  2. Prefer official, documented APIs (e.g. an official "check email
     availability" endpoint) over reverse-engineered internal flows.
  3. Handle rate limiting and errors gracefully — return Status.UNKNOWN
     rather than guessing.
"""

from ..base import BaseModule, Result, Status


class TemplateModule(BaseModule):
    name = "template"

    async def check(self, email: str, client) -> Result:
        try:
            resp = await client.get(
                "https://example.com/api/check",
                params={"email": email},
                timeout=self.timeout,
            )
        except Exception as exc:
            return Result(self.name, Status.ERROR, str(exc))

        # Replace this logic with the real response-parsing rule
        # for the target service.
        if resp.status_code == 200:
            return Result(self.name, Status.FOUND)
        return Result(self.name, Status.NOT_FOUND)
