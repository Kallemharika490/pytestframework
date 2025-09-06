import pytest
import math
def add(a,b):
    return a+b
@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (5, 5, 10),
    (-1, 1, 0),
    (100, 200, 300)
])
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize('test_input', [13,56,7,43,65])
def test_param(test_input):
    assert test_input > (48)


@pytest.mark.parametrize("inp , out", [(2,4),(3,27),(4,256)])
def test_check(inp,out):
    assert (inp**inp) == out


data = [
    ([2,3,4], 'sum', 9),
    ([6,4], 'prod', 24)]

@pytest.mark.parametrize("a,b,c" , data)
def test_data(a,b,c):
    if b == 'sum':
        assert sum(a) == c
    elif b == 'prod':
        assert math.prod(a) == c