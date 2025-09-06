import pytest
pytestmark = [pytest.mark.smoke, pytest.mark.str1]
@pytest.mark.sanity
def test_join():
    s1 = 'Python,Pytest and Automation'
    l1 = ['Python,Pytest', 'and', 'Automation']
    l2 = ['Python','Pytest and Automation']

    assert ' '.join(l1) ==s1
    assert ','.join(l2) ==s1

def test_str1():
    num = 9/4
    s1 = 'I Like ' + 'pytest automation'
    assert str(num) == '2.25'
    assert s1 == 'I Like pytest automation'
