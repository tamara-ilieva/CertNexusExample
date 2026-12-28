# Darko - zbir
# Orhidea - razlika
# Jovan - proizvod
# Filip - kolichnik
# Tamara - stepenuvanje



# Making a dividing function

def divide(a,b):
    if b == 0:
        return "Cannot divide by zero"
    return a/b

print(divide(10, 2))

def power(a, b):
    """
        Function for calculating the value of a^b
    :param a: the first number
    :param b: the second number (the power)
    :return:
    """
    return a**b

def proizvod(a,b):
    return a*b

a = float(input("vnesi a "))
b = float(input("vnesi b "))

rezultat = proizvod(a,b)

print(rezultat)

def proizvod(a, b):
    """
    Function to find the product of two numbers.

    :param a: first number
    :param b: second number
    :return: product of a and b
    """
    return a * b


def difference(a, b):
    """
    Function to find the difference between two numbers
    :param a: the first number
    :param b: the second number
    :return: difference
    """
    return a - b
  
def zbir(a,b):
    """
    Function for adding two numbers
    :param a:
    :param b:
    :return: add of two numbers
    """
    return a+b
