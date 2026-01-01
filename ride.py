print("Chose your ride(1 or 2) \n1. Bike \n2. Car\n")
choice=int(input("Enter your choice :"))

if choice==1 :
    print("What type of bike? \n1. Motorcycle \n2. Scooty")
    c=int(input("Enter your choice again: "))
    if c==1: 
        print("You have selected Motorcycle.")
    elif c==2:
        print("You have selected Scooty.")
    else:
        print("invalid input")
elif choice==2: 
    print("What type of car? \n1. Sedan \n2. SUV")
    c1=int(input("Enter your choice again: "))
    if c1==1: 
        print("You have selected Sedan.")
    elif c1==2:
        print("You have selected SUV.")
    else:
        print("invalid input")
else:
    print("Wronge choice ")