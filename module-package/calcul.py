def addition(a,b):
    return a+b

def soustraction(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b): 
    try:
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a/b
    except ValueError as e:
        print("Error:", e)

def modulo(a,b):
    try:
        if b == 0:
            raise ValueError("Modulo by zero is not allowed.")
        return a%b
    except ValueError as e:
        print("Error:", e)