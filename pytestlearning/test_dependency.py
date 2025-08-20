import pytest

@pytest.mark.usefixtures("dataLoad")
class TestHomeScreen:

    def test_loginScreen(self):
        print("logged into welcome page")
    def test_welcomeScreen(self):
        print("logged into Home page")
    def test_enterUserName(self,dataLoad):
        print(dataLoad[1])
    def test_multiplebrowser(self,multipleDataLoad):
        print(multipleDataLoad)

    
    