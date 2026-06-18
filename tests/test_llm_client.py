import pytest

from lms_cli.core.llm_client import LLMClient


def test_llm_client_complete_is_not_implemented():
    client = LLMClient(model="test")

    with pytest.raises(NotImplementedError):
        client.complete("hello")
