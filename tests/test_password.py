import pytest

def is_valid_password(password):
    return len(password) >= 8

@pytest.mark.parametrize("password,expected,message",[("abc",False,"expecting false"),("abcdefg",False,"Expecting false"),("abcdefgh",True,"Expecting true")])
@pytest.mark.smoke
def test_password(password,expected,message):
    print(f"for password : {password} expecting {message}")
    assert is_valid_password(password) == expected




@pytest.mark.parametrize("age",[(25)])
def can_vote(age):
    return age >= 18