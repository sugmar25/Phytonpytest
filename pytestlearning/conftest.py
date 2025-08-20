import pytest
@pytest.fixture(scope="class")
def envSetup():
    print("set the required environment")
    yield
    print("close the browser")

@pytest.fixture()
def dataLoad():
    print("Provide the login details here")
    return ["Sugumar","New life germany","Python"]

@pytest.fixture(params=["chrome","firefox","IE"])
def multipleDataLoad(request):
    print("executing different set of data")
    return(request.param)
