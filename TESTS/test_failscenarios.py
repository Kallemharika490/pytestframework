import pytest

##@pytest.mark.xfail(reason = "this is out of index")
def test_join1():
    letters = 'abcdefghij'
    assert letters[10]

@pytest.mark.xfail(reason = "cant be concatinated")
def test_join2():
    letters = 'abcd'
    num = 'acb'
    assert letters + num == 'abcdcb'
