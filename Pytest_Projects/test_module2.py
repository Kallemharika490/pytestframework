

class TestMathOperators:
    def setup_method(self):
        self.a = 2
        self.b = 3

    def test_add(self):
        result = self.a + self.b
        assert result == 5



