# Build a calculate that is first and foremost a calculator, but also has the ability to perform basic AI functions such as natural language processing and machine learning. The calculator should be able to handle basic arithmetic operations, as well as more complex calculations such as trigonometry and logarithms. Additionally, the calculator should be able to understand and respond to natural language queries, allowing users to ask questions in plain English and receive accurate answers. Finally, the calculator should have the ability to learn from user input and improve its performance over time through machine learning algorithms.


import math

# takes basic input and perform computaions

print("CalxAI")

a = float(input("enter figure: "))

operation = input("operation and show:")

b = float(input("enter figure: "))

if operation == "+":
    print("Answer:" + str(a + b))
elif operation == "-":
    print("Answer:" + str(a - b))


print("Answer:", (a + b))
print(b + a)
print(a + b)

int("Answer:", (a - b))
print(a - b)

print("Answer:", (a * b))
