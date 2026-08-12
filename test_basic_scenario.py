import pytest

def setup_module(module):
    print(f"Setting up for module: {module.__name__}")

def teardown_module(module):
    print(f"Tearing down after module: {module.__name__}")
def setup_function(function):
    print(f"Setting up for {function.__name__}")

def teardown_function(function):
    print(f"Tearing down after {function.__name__}")

def test_login():

    print("Testing login functionality")



def test_logout():
    print("Testing logout functionality")