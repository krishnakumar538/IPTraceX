import pytest

from modules.ip_intelligence import validate_ip


def test_valid_ipv4():

    result = validate_ip("8.8.8.8")

    assert str(result) == "8.8.8.8"


def test_valid_ipv6():

    result = validate_ip("2001:4860:4860::8888")

    assert result.version == 6


def test_invalid_ip():

    with pytest.raises(ValueError):
        validate_ip("999.999.999.999")


def test_private_ip():

    result = validate_ip("192.168.1.1")

    assert result.is_private

