import pytest
import math


class TestCircle:

    def test_circle_area(self, circle):
        assert circle.area() == pytest.approx(78.53981633974483)

    def test_circle_perimeter(self, circle):
        expected_perimeter = 2 * math.pi * 5
        assert circle.perimeter() == pytest.approx(expected_perimeter)


class TestRectangle:

    def test_rectangle_area(self, rectangle):
        expected_area = 4 * 5
        assert rectangle.area() == expected_area

    def test_rectangle_perimeter(self, rectangle):
        expected_perimeter = 2 * (4 + 5)
        assert rectangle.perimeter() == expected_perimeter


def test_multiple_shapes(circle, rectangle):
    assert circle.area() != rectangle.area()
    assert circle.perimeter() != rectangle.perimeter()

@pytest.mark.parametrize("radius, expected_area", [(5, 78.53981633974483), (10, 314.1592653589793)])
def test_multiple_parameter_circle(circle, radius, expected_area):
    circle.radius = radius
    assert circle.area() == pytest.approx(expected_area)

@pytest.mark.parametrize("width, height, expected_area", [(4, 5, 20), (10, 2, 20)])
def test_multiple_parameter_rectangle(rectangle, width, height, expected_area):
    rectangle.width = width
    rectangle.height = height
    assert rectangle.area() == expected_area
