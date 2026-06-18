"""Profile management helpers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    """Named profile settings."""

    name: str


def get_profile(name: str = "default") -> Profile:
    """Return a profile by name."""
    return Profile(name=name)
