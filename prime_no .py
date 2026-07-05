print("#" * 30)
print("     PRIME NUMBER CHECKER        ")
print("#" * 30)
while True:
    number = int(input("Enter the number : "))
    for i in range(2,number):
        if (number%i==0):
            print(f"{number} is not Prime")
            print(f"Smallest divisior of {number} is {i}")
            break
        else:
            print(f"{number} is a Prime Number")
            break
    choice = input("Do you want to check another number(Y/N) :").upper()
    if choice != "Y" :
        break
            
    