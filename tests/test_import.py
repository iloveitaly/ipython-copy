"""Test ipython-copy."""

import ipython_copy


def test_import() -> None:
    """Test that the package can be imported."""
    assert isinstance(ipython_copy.__name__, str)


def test_version() -> None:
    """Test that the version is available."""
    assert isinstance(ipython_copy.__version__, str)
