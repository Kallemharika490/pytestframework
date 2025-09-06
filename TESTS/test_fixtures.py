import pytest

@pytest.fixture()
def setup_list():
    print('\n in fixtures.. \n')
    city = ['New york', 'india', 'singapore', 'america']
    return city

def test_lis(setup_list):
    print(setup_list[1:3])
    assert setup_list[0]== 'New york'