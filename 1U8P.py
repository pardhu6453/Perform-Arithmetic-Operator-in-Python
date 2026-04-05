def calc(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b
    else:
        return "Invalid operator"

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
o = input("Enter operator (+, -, *, /): ")

result = calc(x, y, o)
print("Result:", result)
