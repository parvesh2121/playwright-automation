from collections.abc import Mapping
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Settings:
    environment: str
    base_url: str | None
    timeout_ms: int

    @classmethod
    def load(cls, env: Mapping[str, str]) -> "Settings":
        name = env.get("TEST_ENV", "local").lower()
        if name not in {"local", "qa", "staging"}:
            raise ValueError("TEST_ENV must be local, qa or staging")
        url = env.get("BASE_URL") or env.get(f"{name.upper()}_BASE_URL")
        if not url and name != "local":
            raise ValueError(f"Set {name.upper()}_BASE_URL or BASE_URL")
        if url:
            parsed = urlsplit(url)
            if (parsed.scheme not in {"http", "https"} or not parsed.hostname
                    or parsed.username is not None or parsed.query or parsed.fragment
                    or any(c.isspace() for c in url) or parsed.port == 0):
                raise ValueError("Use an HTTP(S) base URL without credentials, query or fragment")
        timeout = int(env.get("ACTION_TIMEOUT_MS", "10000"))
        if not 1 <= timeout <= 120000:
            raise ValueError("ACTION_TIMEOUT_MS must be between 1 and 120000")
        return cls(name, url, timeout)
