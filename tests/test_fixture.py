import pytest

@pytest.fixture
def user():
    print("create user")
    yield{"name":"gagan","balance":500}
    print("delete user")

def test_user_name(user):
    assert user["name"] == "gagan"

def test_user_balance(user):
    user["balance"] = user["balance"] - 200
    assert user["balance"] == 300