print("#"* 35)
print("MOVIE TICKET BOOKING SYSTEM   ")
print("#"* 35)
seats = 10 

while seats > 0 :
    print(f"Seats Available : {seats}")
    booked = int(input("Enter the number of Seats you wanna booked : "))
    if booked <= seats:
         seats -= booked
         print(f"Booked ! Seats Left : {seats}")
    else :
          print("Seats are not Enough")

print("Seats are not Available ")
    

    
 
 