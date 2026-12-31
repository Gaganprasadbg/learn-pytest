import pytest

@pytest.fixture(scope="session")
def token():
    print("\n login")
    yield"abc123"
    print("\nlogout")

@pytest.fixture
def cart():
    print("\n new cart")
    return []