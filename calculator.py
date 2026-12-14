while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Floor Division")
    print("7. Exit")

    try:
         choice = int(input("choose an operation: "))

    except   ValueError: 
        print("Please enter numbers only")
        continue

    if choice == 7:
       print("Exiting calculator..")
       break

    if choice < 1 or choice > 7:
        print("Invalid choice")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    except   ValueError:
          print("Please enter valid numbers!")
          continue   

    if choice == 1:
        print("Result:", num1 + num2)

    elif choice == 2:
        print("Result:", num1 - num2)

    elif choice == 3:
        print("Result:", num1 * num2)

    elif choice == 4:
        if num2 != 0:
            print("Result:", num1/num2)
        else:
            print("Cannot divide by Zero")
    elif choice == 5:
        print("Result:", num1 % num2)

    elif choice == 6:
        if num2 != 0:
            print("Result:", num1 // num2)
        else:
            print("Cannot divide by Zero")        
    

