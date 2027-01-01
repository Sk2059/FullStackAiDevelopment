import pytest 
from CodeSource import functions

def test_Add():
    assert functions.Add(2, 3) == 5

def test_Add_strings():
    assert functions.Add("Hello", "World") == "HelloWorld"

def test_Divide():
    assert functions.Divide(10, 2) == 5

def test_Divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        functions.Divide(10, 0)

@pytest.mark.slow
def test_SlowFunction():
    result = functions.Add("hello", "world")
    assert result == "helloworld"

@pytest.mark.skip(reason="Skipping this test for demonstration purposes")
def test_SkipFunction():
    result = functions.Add(1, 2)
    assert result == 3