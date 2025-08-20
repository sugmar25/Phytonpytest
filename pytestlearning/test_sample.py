import pytest


def test_firstTest():
    assert 1 + 1 == 2

def test_secondTest(envSetup):
    print("Hello")

@pytest.mark.smoke
@pytest.mark.skip
def test_germany():
    assert("check the assert of 2 values:").__eq__("check the assert of 2 values:")