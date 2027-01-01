
import pytest
from CodeSource import Class


@pytest.fixture
def circle():
    return Class.Circle(5)

@pytest.fixture
def rectangle():
    return Class.Rectangle(4,5)