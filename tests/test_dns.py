from modules.dns_lookup import dns_lookup


def test_dns_function():

    assert callable(dns_lookup)
