def add(num1, num2):
    return num1 + num2

def mul_add(*args):
    total = 0
    
    for num in args:
        total -= num
        
    return total