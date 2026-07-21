while True:
    print("\n------ PYTHON ASSIGNMENTS ------")
    print("1. Salary Tax")
    print("2. Largest of Three Numbers")
    print("3. Login System")
    print("4. Positive Even/Odd")
    print("5. ATM Withdrawal")
    print("6. Student Result")
    print("7. 3-Digit Number")
    print("8. Valid Triangle")
    print("9. Second Largest")
    print("10. Check Alphabet")
    print("11. Electricity Bill")
    print("12. Movie Ticket")
    print("13. Login with 3 Attempts")
    print("14. Palindrome Number")
    print("15. Shopping Discount")
    print("16. Traffic Signal")
    print("17. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        salary = float(input("Enter salary: "))
        if salary < 250000:
            print("No Tax")
        elif salary <= 500000:
            print("Tax = 5%")
        elif salary <= 1000000:
            print("Tax = 20%")
        else:
            print("Tax = 30%")

    elif choice == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        c = int(input("Enter third number: "))
        if a > b:
            if a > c:
                print("Largest =", a)
            else:
                print("Largest =", c)
        else:
            if b > c:
                print("Largest =", b)
            else:
                print("Largest =", c)

    elif choice == 3:
        user = input("Username: ")
        pwd = input("Password: ")
        if user == "admin" and pwd == "1234":
            print("Login Successful")
        else:
            print("Login Failed")

    elif choice == 4:
        num = int(input("Enter number: "))
        if num > 0:
            if num % 2 == 0:
                print("Positive Even")
            else:
                print("Positive Odd")
        else:
            print("Not Positive")

    elif choice == 5:
        balance = 10000
        amount = int(input("Enter withdrawal amount: "))
        if amount <= balance:
            if amount <= 5000:
                print("Transaction Successful")
            else:
                print("Withdrawal Limit Exceeded")
        else:
            print("Insufficient Balance")

    elif choice == 6:
        marks = int(input("Enter marks: "))
        if marks >= 35:
            print("Pass")
            if marks >= 75:
                print("Distinction")
            elif marks >= 60:
                print("First Class")
        else:
            print("Fail")

    elif choice == 7:
        num = int(input("Enter number: "))
        if 100 <= abs(num) <= 999:
            print("3-Digit Number")
        else:
            print("Not a 3-Digit Number")

    elif choice == 8:
        a = int(input("Angle1: "))
        b = int(input("Angle2: "))
        c = int(input("Angle3: "))
        if a + b + c == 180:
            print("Valid Triangle")
        else:
            print("Invalid Triangle")

    elif choice == 9:
        a = int(input("First number: "))
        b = int(input("Second number: "))
        c = int(input("Third number: "))
        if (a > b and a < c) or (a > c and a < b):
            print("Second Largest =", a)
        elif (b > a and b < c) or (b > c and b < a):
            print("Second Largest =", b)
        else:
            print("Second Largest =", c)

    elif choice == 10:
        ch = input("Enter character: ")
        if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):
            print("Alphabet")
        else:
            print("Not Alphabet")

    elif choice == 11:
        units = int(input("Enter units: "))
        if units <= 100:
            bill = 0
        elif units <= 200:
            bill = (units - 100) * 5
        else:
            bill = 100 * 5 + (units - 200) * 10
        print("Bill =", bill)

    elif choice == 12:
        age = int(input("Enter age: "))
        if age < 12:
            print("Child Ticket")
        elif age > 60:
            print("Senior Citizen Ticket")
        else:
            print("Adult Ticket")

    elif choice == 13:
        user = input("Username: ")
        if user == "admin":
            for i in range(3):
                pwd = input("Password: ")
                if pwd == "1234":
                    print("Login Successful")
                    break
            else:
                print("Account Blocked")
        else:
            print("Invalid Username")

    elif choice == 14:
        num = input("Enter number: ")
        if num == num[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")

    elif choice == 15:
        amount = float(input("Enter shopping amount: "))
        if amount >= 5000:
            discount = amount * 0.20
        elif amount > 2000:
            discount = amount * 0.10
        else:
            discount = 0
        print("Discount =", discount)
        print("Final Amount =", amount - discount)

    elif choice == 16:
        signal = input("Enter signal (Red/Yellow/Green): ")
        if signal == "Red":
            print("Stop")
        elif signal == "Yellow":
            print("Ready")
        elif signal == "Green":
            print("Go")
        else:
            print("Invalid Signal")

    elif choice == 17:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")