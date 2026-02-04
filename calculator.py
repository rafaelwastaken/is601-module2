#!/usr/bin/env python3
# Simple calculator app with basic arithmetic operations

def get_user_str_input(prompt:str) -> str:
    """
    Get user input as a string.

    Args:
        prompt (str): The prompt message to display to the user.

    Returns:
        str: The user's input as a string.
    """
    user_input = input(prompt)
    return user_input
    
def get_user_float_input(prompt:str) -> float:
    """
    Get user input as a float.

    Args:
        prompt (str): The prompt message to display to the user.

    Returns:
        float: The user's input as a float.
    """
    while True:
        try:
            user_input = get_user_str_input(prompt)
            user_input = float(user_input)
            break
        except ValueError:
            print("Invalid input, please enter a valid number")
    return user_input

def add(x: float, y: float) -> float:
    """
    Add two numbers.

    Args:
        x (float): The first number.
        y (float): The second number.

    Returns:
        float: The sum of x and y.
    """
    return x + y

def subtract(x: float, y: float) -> float:
    """
    Subtract two numbers.

    Args:
        x (float): The first number.
        y (float): The second number.

    Returns:
        float: The difference of x and y.
    """
    return x - y

def multiply(x: float, y: float) -> float:
    """
    Multiply two numbers.

    Args:
        x (float): The first number.
        y (float): The second number.

    Returns:
        float: The product of x and y.
    """
    return x * y

def divide(x: float, y: float) -> float:
    """
    Divide two numbers.

    Args:
        x (float): The dividend.
        y (float): The divisor.

    Returns:
        float: The quotient of x and y.
    """
    return x / y

def power(x: float, y: float) -> float:
    """
    Raise a number to a power.

    Args:
        x (float): The base number.
        y (float): The exponent.

    Returns:
        float: x raised to the power of y.
    """
    return x ** y

def modulo(x: float, y: float) -> float:
    """
    Get the remainder of division.

    Args:
        x (float): The dividend.
        y (float): The divisor.

    Returns:
        float: The remainder of x divided by y.
    """
    return x % y

def floor_divide(x: float, y: float) -> float:
    """
    Divide two numbers and return the floor of the result.

    Args:
        x (float): The dividend.
        y (float): The divisor.

    Returns:
        float: The floor of x divided by y.
    """
    return x // y

def calculator() -> None:
    """
    Run the calculator application

    Allows the user to perform basic arithmetic operations (add, subtract, multiply, divide)
    on numbers and perform multiple calculations in succession.
    """
    # Dict of operation names mapped to their respective functions
    operation_functions = {
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide,
        'power': power,
        'modulo': modulo,
        'floor_divide': floor_divide
    }

    while True:
        # Get operation from user
        operation = get_user_str_input("Enter operation (add, subtract, multiply, divide, power, modulo, floor_divide, exit): ").strip().lower()
        if operation == 'exit':
            exit()
        # Check if the operation is supported
        if operation not in operation_functions:
            print("Invalid operation. Please try again.")
            continue
        
        # Get numbers from user
        num_1 = get_user_float_input("Enter first number: ")
        num_2 = get_user_float_input("Enter second number: ")

        try:
            result = operation_functions[operation](num_1, num_2)
            print(f"Result: {result}")
        except ZeroDivisionError:
            # Division by zero is bad
            print('Error: Division by zero')

if __name__ == "__main__":
    calculator()
