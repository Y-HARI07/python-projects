while True:
    print("-----------------WELCOME TO THE CALCULATOR PROGRAM------------------\n")
    print("!!!---------This calculator performs operations on two numbers--------!!!\n")
    print("-----Select operation from the following options-----\n")
    print("1. ADDITION")
    print("2. SUBTRACTION")
    print("3. MULTIPLICATION")
    print("4. DIVISION")
    print("5. EXIT\n")

    ch = input("Enter your choice from above (1/2/3/4/5): ")

    if ch in ("1", "2", "3", "4"):
        n1 = float(input("Enter first number: \n"))
        n2 = float(input("Enter second number: \n"))

        if ch == "1":
            print(f"The sum is: {n1 + n2}")

        elif ch == "2":
            print(f"The difference is: {n1 - n2}")
  

        elif ch == "3":
            print(f"The product is: {n1 * n2}")


        elif ch == "4":
            print("--DIVISION SELECTED--")

            if n2 != 0:
                print(f"The quotient is: {n1 / n2}")

            else:
                print("Error! Division by zero is not allowed!")
                print("----------ZERO DIVISION ERROR----------")
                print("Please try again with a non-zero divisor\n")
        
    elif ch == "5":
         print('''Exiting.....
                   ---------- THE CALCULATOR PROGRAM----------\n''')
         break

    else:
        print("Invalid input! Please select a valid operation (1/2/3/4/5)")
