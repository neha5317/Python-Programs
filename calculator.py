print("+-"* 25)
print("                 CALCULATOR           "      )
print("+-"* 25)


def add(a , b) :
    return a + b

def Subtract(a , b) :
    return a - b

def Multiply(a , b) :
    return a * b

def Divide(a , b) :
    return a / b
    
while True:
    print()
    print(" 1 : ADD")
    print(" 2 : Subtract")
    print(" 3 : Multiply")
    print(" 4 : Divide")
    print(" 5 : Exit")
    print()

    option = input("Select the Operation(1/2/3/4/5): ")
    if option == "5" :
        break
    elif option in ("1","2","3","4") :
          num1 = int(input("Enter the 1st number : "))
          num2 = int(input("Enter the 2nd number : "))

          if option == "1":
                print(f"The Sum of {num1} and {num2} is : {add(num1 , num2)}")
          elif option == "2":
                print(f"The Subtraction of {num1} and {num2} is : {Subtract(num1 , num2)}")
          elif option == "3":
                print(f"The Product of {num1} and {num2} is : {Multiply(num1 , num2)}")
          elif option == "4":
                print(f"The Division of {num1} and {num2} is : {Divide(num1 , num2)}")
                    
    else:
                print("Plz Enter the valid optiion")



    
    

