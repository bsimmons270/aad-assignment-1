def menu():
    buf = "" #string variable that will be collected, must be outside of while loop to hold value


    while True: #while loop is best fit for this task because it will continue to run as long as option 4 is not selected while showing the 4 print statments each time a choise is made
        print("Option 1: Append data to the input buffer")
        print("Option 2: Clear the input buffer")
        print("Option 3: Display the input buffer")
        print("Option 4: Exit the program")
        opt = input("Enter option: ") #variable that is chosing which task we want to run

        if opt == '1':
            data = input("Enter the data to append: ")
            buf += data #string value to be healed in buffer variable outside of while loop
        elif opt == '2':
            buf = "" #clears string from choice 1
        elif opt == '3':
            print("Input buffer: ", buf) #print string entered from choice 1
        elif opt == '4':
            break #end the code
        else:
            print("Invalid: Please enter 1, 2, 3, or 4.") #here to remind user that your choises are 1, 2, 3, or 4

menu()