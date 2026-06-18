from lms_cli.core.profiles import Profile, get_profile


def test_get_profile_returns_profile():
    profile = get_profile("dev")

    assert isinstance(profile, Profile)
    assert profile.name == "dev"
