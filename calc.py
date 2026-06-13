first_element = float(input("Enter the first element= "))
second_element = float(input("Enter the second element= "))

operator = input("Enter the operator=")

if operator == "+":
    result = first_element + second_element
    print("The result is: ", result)
elif operator == "-":
    result = first_element - second_element
    print("The result is: ", result)
elif operator == "*":
    result = first_element * second_element
    print("The result is: ", result)
elif operator == "/":
    result = first_element / second_element
    print("The result is: ", result)
else:
    print("Invalid operator")
    