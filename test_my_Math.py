from my_Math import add, mul_add

def test_add():
    assert add(2, 3) == 5
    
def test_mul_add():
    assert mul_add(1, 4, 5, 3, 6) == 19