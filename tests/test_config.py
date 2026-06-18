from lms_cli.core.config import Config, load_config


def test_load_config_returns_config():
    config = load_config()

    assert isinstance(config, Config)
    assert config.profile == "default"
