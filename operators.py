def main():
    print("--- Python Assignment Program ---")
    print("1. Find larger of two numbers")
    print("2. Logical operators check (Range & String)")
    print("3. Simple calculator")
    print("4. Age classifier")
    print("5. Simple login system")
    
    choice = input("\nSelect a program to run (1-5): ")

    # 1. Compare Two Integers
    if choice == "1":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        if num1 > num2:
            print(f"Larger number: {num1}")
        elif num2 > num1:
            print(f"Larger number: {num2}")
        else:
            print("Both numbers are equal.")

    # 2. Logical Operators Evaluation
    elif choice == "2":
        # Condition 1: Number range check
        number = int(input("Enter a number: "))
        if number >= 10 and number <= 20:
            print(f"{number} is within the range 10-20.")
        else:
            print(f"{number} is outside the range 10-20.")
            
        # Condition 2: String check
        text = input("Enter a string: ")
        if text != "" and len(text) > 5:
            print("The string is not empty and is longer than 5 characters.")
        else:
            print("The string is empty or 5 characters or less.")

    # 3. Simple Calculator
    elif choice == "3":
        operation = input("Enter operation (+, -, *, /): ")
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))
        
        if operation == "+":
            print(f"Result: {n1 + n2}")
        elif operation == "-":
            print(f"Result: {n1 - n2}")
        elif operation == "*":
            print(f"Result: {n1 * n2}")
        elif operation == "/":
            if n2 != 0:
                print(f"Result: {n1 / n2}")
            else:
                print("Error: Cannot divide by zero.")
        else:
            print("Invalid operation.")

    # 4. Age Classifier
    elif choice == "4":
        age = int(input("Enter age: "))
        if age < 13:
            print("Category: Child")
        elif age < 20:
            print("Category: Teenager")
        elif age < 65:
            print("Category: Adult")
        else:
            print("Category: Senior")

    # 5. Simple Login System
    elif choice == "5":
        STORED_USER = "admin"
        STORED_PASS = "password123"
        
        username = input("Username: ")
        password = input("Password: ")
        
        if username == STORED_USER and password == STORED_PASS:
            print("Login successful!")
        else:
            print("Access denied: Invalid credentials.")
            
    else:
        print("Invalid choice. Please select between 1 and 5.")

if __name__ == "__main__":
    main()