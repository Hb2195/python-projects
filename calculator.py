while True:
    print("\n--- Calculator ---")
    
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

operation = input("Choose +, -, or *,/: ")

if operation == "+":
    print("Answer is:", num1 + num2)

elif operation == "-":
    print("Answer is:", num1 - num2)

elif operation == "*":
    print("Answer is:", num1 * num2)

elif operation == "/":
    print("Answer is:", num1 / num2)

else:
    print("Invalid operation")
   
    again = input("Do you want to calculate again? (yes/no): ")

    if again == "no":
        print("Goodbye!")
        break
