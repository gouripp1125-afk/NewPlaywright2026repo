import pytest

@pytest.mark.parametrize(
    "x, y, result", [
    (7, 5, 35),(10, 2, 20),(-5, -10, 50),(12, 0, 0),(-5, 9, -45)
])

def test_mult(x, y, result):
    assert multiplication(x, y) == result