import math

history = []
last_answer = None


# ==============================
# INPUT FUNCTIONS
# ==============================

def get_number(message):
    global last_answer

    while True:
        value = input(message).strip()

        if value.lower() == "ans":
            if last_answer is None:
                print("No previous answer available.")
                continue
            return last_answer

        try:
            return float(value)

        except ValueError:
            print("Invalid input! Please enter a number.")


def get_integer(message):
    while True:
        try:
            return int(input(message))

        except ValueError:
            print("Please enter a whole number.")


# ==============================
# CALCULATION FUNCTIONS
# ==============================

def add():
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    return a + b, f"{a} + {b}"


def subtract():
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    return a - b, f"{a} - {b}"


def multiply():
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    return a * b, f"{a} × {b}"


def divide():
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")

    if b == 0:
        return None, "Cannot divide by zero!"

    return a / b, f"{a} ÷ {b}"


def power():
    a = get_number("Enter base: ")
    b = get_number("Enter power: ")
    return a ** b, f"{a} ^ {b}"


def square():
    a = get_number("Enter number: ")
    return a ** 2, f"{a}²"


def cube():
    a = get_number("Enter number: ")
    return a ** 3, f"{a}³"


def square_root():
    a = get_number("Enter number: ")

    if a < 0:
        return None, "Cannot find square root of a negative number!"

    return math.sqrt(a), f"√{a}"


def sine():
    angle = get_number("Enter angle in degrees: ")
    result = math.sin(math.radians(angle))
    return result, f"sin({angle}°)"


def cosine():
    angle = get_number("Enter angle in degrees: ")
    result = math.cos(math.radians(angle))
    return result, f"cos({angle}°)"


def tangent():
    angle = get_number("Enter angle in degrees: ")
    result = math.tan(math.radians(angle))
    return result, f"tan({angle}°)"


def logarithm():
    a = get_number("Enter positive number: ")

    if a <= 0:
        return None, "Log requires a positive number!"

    return math.log10(a), f"log({a})"


def natural_log():
    a = get_number("Enter positive number: ")

    if a <= 0:
        return None, "Natural log requires a positive number!"

    return math.log(a), f"ln({a})"


def factorial():
    a = get_integer("Enter a non-negative integer: ")

    if a < 0:
        return None, "Factorial cannot be negative!"

    return math.factorial(a), f"{a}!"


# ==============================
# HISTORY
# ==============================

def show_history():

    if not history:
        print("\nNo calculations yet.")
        return

    print("\n========== HISTORY ==========")

    for number, calculation, result in history:
        print(f"{number}. {calculation} = {result}")

    print("=============================")


# ==============================
# MAIN PROGRAM
# ==============================

while True:

    print("\n==========================================")
    print("        🧮 SCIENTIFIC CALCULATOR")
    print("==========================================")

    print("\nBasic Operations")
    print("+     Addition")
    print("-     Subtraction")
    print("*     Multiplication")
    print("/     Division")

    print("\nScientific Operations")
    print("^     Power")
    print("s     Square")
    print("c     Cube")
    print("r     Square Root")
    print("sin   Sine")
    print("cos   Cosine")
    print("tan   Tangent")
    print("log   Log10")
    print("ln    Natural Log")
    print("!     Factorial")

    print("\nOther")
    print("h     Show History")
    print("clear Clear History")
    print("q     Quit")

    print("==========================================")

    operator = input("Choose an operation: ").lower().strip()


    # QUIT
    if operator == "q":

        print("\nThank you for using the calculator!")
        print("Goodbye! 👋")

        break


    # HISTORY
    elif operator == "h":

        show_history()
        continue


    # CLEAR HISTORY
    elif operator == "clear":

        history.clear()

        print("\nHistory cleared!")

        continue


    # CALCULATIONS

    if operator == "+":

        result, calculation = add()


    elif operator == "-":

        result, calculation = subtract()


    elif operator == "*":

        result, calculation = multiply()


    elif operator == "/":

        result, calculation = divide()


    elif operator == "^":

        result, calculation = power()


    elif operator == "s":

        result, calculation = square()


    elif operator == "c":

        result, calculation = cube()


    elif operator == "r":

        result, calculation = square_root()


    elif operator == "sin":

        result, calculation = sine()


    elif operator == "cos":

        result, calculation = cosine()


    elif operator == "tan":

        result, calculation = tangent()


    elif operator == "log":

        result, calculation = logarithm()


    elif operator == "ln":

        result, calculation = natural_log()


    elif operator == "!":

        result, calculation = factorial()


    else:

        print("\n❌ Invalid operation!")
        continue


    # SHOW RESULT

    if result is None:

        print("\n❌ Error:", calculation)

    else:

        last_answer = result

        history.append(
            (len(history) + 1, calculation, result)
        )

        print("\n✅ RESULT =", result)