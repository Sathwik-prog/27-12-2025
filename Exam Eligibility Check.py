a = input("Do you have a medical condition Y or N: ")
atten = int(input("Enter the attendence of student in pertentage: "))

if a == 'Y':
    print("You are allowed")

else:
    if atten >= 75:
        print("Allowed")

    else:
        print("not Allowed")
