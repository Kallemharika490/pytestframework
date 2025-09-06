import pytest
import sys
pytestmark = pytest.mark.skipif(sys.platform == "win34", reason="not supported on Windows")


def test_exc():
    with pytest.raises(Exception) as excinfo:
        assert(0,1,2) == (1,2,3)
    print(str(excinfo))
