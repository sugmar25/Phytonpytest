import pytest

@pytest.mark.xfail
def test_demo():
    str ="Learning Pytest";
    assert str == "Learning","Test failed because condition not matching"

@pytest.mark.smoke
def test_loginscreen():
    str = "enter username"
    assert str =="enter username","user name not entered"


def test_loginscreenPass():
    str ="enter password"
    assert str == "enter password","password not entered"