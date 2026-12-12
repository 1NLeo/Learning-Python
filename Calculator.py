while True:
    print ("--------------------")
    print ("|   Calculator       |")
    print ("| [1] Sum            |")
    print ("| [2] Subtraction    |")
    print ("| [3] Multiplication |")
    print ("| [4] Division       |")
    print ("| [5] Exponentiation |")
    print ("| [6] Exit           |")
    print ("--------------------")

    opt = int(input("Enter one option: "))

    if opt == 6:
        print ("Exiting...")
        break

    match opt:
        case 1: 
            print ("Sum")
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            print ("Result: ", num1 + num2)
        case 2: 
            print ("Subtraction")
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            print ("Result: ", num1 - num2)
        case 3: 
            print ("Multiplication")
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            print ("Result: ", num1 * num2)
        case 4: 
            print ("Division")
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
            print (f"Result: {num1/num2:.2f} ")
        case 5: 
            print ("Exponentiation")
            num1 = float(input("Enter the exponent: "))
            num2 = float(input("Enter the power "))
            print (f"Result: {num1**num2:.2f} ")
        case 6:
            print("Exiting...")
            break
        
