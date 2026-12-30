from collections.abc import Mapping
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Credentials:
    username: str = field(repr=False)
    password: str = field(repr=False)

    @classmethod
    def load(cls, environment: str, env: Mapping[str, str]) -> "Credentials":
        prefix = environment.upper()
        names = (f"{prefix}_LOGIN_USERNAME", f"{prefix}_LOGIN_PASSWORD")
        missing = [name for name in names if not env.get(name)]
        if missing:
            raise ValueError("Missing login settings: " + ", ".join(missing))
        return cls(env[names[0]], env[names[1]])
