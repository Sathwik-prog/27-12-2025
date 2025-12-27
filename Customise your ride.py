print("Select Your Ride: ")
print("1. Bike")
print("2. Car")
choice = int(input("Enter Your Choice: "))
if(choice == 1):

    print("What Type of Bike? ")

    print("1. Kawasaki\n")

    print("2. Harley Davidson")

    choice2 = int(input("Enter Your Choice2: "))

    if choice2 == 1:
        print("You Have Selected Kawasaki")
    else:
        print("You Have Selected Harley Davidson")
elif(choice == 2):
    print("What Type of Car?")
    print("1. BMW")

    print("2. Buggati")

    choice3 = int(input("Enter Your Choice3: "))

    if choice3 == 1:

        print("You Have Selected BMW")

    else:

        print("You Have Selected Buggati")

else:

       print("Wrong Choice")
    