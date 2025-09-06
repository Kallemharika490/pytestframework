import pytest
## calling the fixture from a function
@pytest.fixture()
def setup04(request):
    print('\n i fixture scope')
    print("\n fixture scope: " + str(request.scope))
    print("\n calling function: " + str(request.function.__name__))
    print('\n calling function:' + str(request.module.__name__))