"""
exceptions.py
Our own exception classes (OOP: one base class and children).

Playwright does not raise Selenium exceptions. Its own errors are
playwright.sync_api.TimeoutError (the same idea as Selenium's TimeoutException)
and playwright.sync_api.Error (the general error). The page objects catch these
and raise the clearer exceptions below.
"""


class ZenPortalError(Exception):
    """Base class for every error raised by this framework."""


class ElementNotFoundError(ZenPortalError):
    """An element did not appear within the explicit wait time."""


class LoginFailedError(ZenPortalError):
    """The portal refused the login (wrong user name or password)."""


class LogoutFailedError(ZenPortalError):
    """The user is still logged in after clicking Logout."""
