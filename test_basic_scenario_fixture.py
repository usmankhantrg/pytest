import pytest



@pytest.fixture(scope="module", autouse=True)
def setup():
    print("Setting up for the test-module")
    yield
    print("Yielding control back to the test")

def test_login():

    print("Testing login functionality")



@pytest.fixture(scope="function", autouse=True)

def before_each_function():
    print("Setting up for each test function")
    yield
    print("Yielding control back from function")
@pytest.mark.usefixtures("setup","before_each_function")
def test_logout():
    print("Testing logout functionality")