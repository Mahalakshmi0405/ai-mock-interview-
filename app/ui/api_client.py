import httpx


def friendly_http_error(exc: httpx.HTTPError, action: str) -> str:
    if isinstance(exc, httpx.ConnectError):
        return f"{action}: the backend server is not running. Start it on http://127.0.0.1:8000 and try again."
    if isinstance(exc, httpx.TimeoutException):
        return f"{action}: the request timed out. Please try again."
    return f"{action}: {str(exc)}"
