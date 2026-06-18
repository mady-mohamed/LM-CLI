"""Configuration loading and access helpers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    """Runtime configuration for the CLI."""

    profile: str = "default"


def load_config(profile: str = "default") -> Config:
    """Load configuration for a profile."""
    return Config(profile=profile)
