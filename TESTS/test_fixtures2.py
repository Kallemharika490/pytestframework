import pytest

filename = 'textfile.py'

@pytest.fixture()
def setup():
    f = open(filename, 'w')
    f.write('Pytest is good')
    f.close()
    f = open(filename, 'r+')
    yield f
    f.close()


def test_file(setup):
    assert(setup.readline())== 'Pytest is good'