def get_mock_module(config):
    """
    Import and return the actual "mock" module. By default this is
    "unittest.mock", but the user can force to always use "mock" using
    the mock_use_standalone_module ini option.
    """
    if parse_ini_boolean(config.getini("mock_use_standalone_module")):
        import mock  # noqa: UP026

        return mock

    import unittest.mock

    return unittest.mock


def parse_ini_boolean(value: bool | str) -> bool:
    if isinstance(value, bool):
        return value
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    raise ValueError(f"unknown string for bool: {value!r}")
