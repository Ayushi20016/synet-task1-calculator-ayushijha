


print("===================================")
print("        PYTHON CALCULATOR          ")
print("===================================")


history = []

while True:

    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. View History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

   
    if choice == "8":
        print("\nThank you for using the calculator.")
        print("Program closed successfully.")
        break

    
    elif choice == "7":

        if len(history) == 0:
            print("\nNo calculation history found.")

        else:
            print("\n===== Calculation History =====")

            for item in history:
                print(item)

        continue

    
    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("\nInvalid choice! Please enter a valid option.")
        continue

    try:

       
        first_number = eval(input("\nEnter first number: "))
        second_number = eval(input("Enter second number: "))

        
        if choice == "1":
            answer = first_number + second_number
            result = f"{first_number} + {second_number} = {answer}"

        
        elif choice == "2":
            answer = first_number - second_number
            result = f"{first_number} - {second_number} = {answer}"

       
        elif choice == "3":
            answer = first_number * second_number
            result = f"{first_number} × {second_number} = {answer}"

       
        elif choice == "4":

            if second_number == 0:
                print("\nDivision by zero is not allowed!")
                continue

            answer = first_number / second_number
            result = f"{first_number} ÷ {second_number} = {answer}"

        
        elif choice == "5":
            answer = first_number % second_number
            result = f"{first_number} % {second_number} = {answer}"

        
        elif choice == "6":
            answer = first_number ** second_number
            result = f"{first_number} ^ {second_number} = {answer}"

        
        print("\n" + result)

        
        history.append(result)

    except:
        print("\nInvalid input! Please enter numeric values only.")

