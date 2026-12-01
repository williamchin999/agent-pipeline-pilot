from app.calc import add, subtract

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 4) == -4

def test_multiply():
    from app.calc import multiply
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 9) == 0
