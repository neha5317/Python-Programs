print("#" * 25)
print("     Fabonacii Series     ")
print("#" * 25)
print()
while True :
    Number = int(input("Enter the number (0 for exit): "))
    
    if Number == 0:
        break
    else:
        x = 0
        y = 1
        print("Fabonacii Series :")

        for i in range (Number):
            print( x, end=" ")
            
            z = x + y
            x = y
            y = z
    print()
    
     
