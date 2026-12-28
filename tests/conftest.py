import pytest

LANGUAGES = ("go", "python-async", "python", "rust", "typescript")


def pytest_addoption(parser):
    parser.addoption("--service", help="only test this service")


def pytest_collection_modifyitems(items):
    """Keep the tests that share one built package on one worker, so that it is built once."""
    for item in items:
        if "/sdks/" in str(item.path):
            language = next((name for name in LANGUAGES if name in item.name), "")
            item.add_marker(pytest.mark.xdist_group(f"{item.path.stem}-{language}"))
