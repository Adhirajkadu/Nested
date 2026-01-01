medical=(input("Did you have a medical cause Y or N :"))
a=int(input("Enter the attendence of the student :"))

if medical=='Y' :
    print("Allowed")
elif medical=='N':
    if a>= 75:
        print("Allowed")
    else:
        print("Not allowed")
else:
    print("invalid input")