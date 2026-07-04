bill ={}
total = 0
max_item = 4
print("="*30)
print("         TOY SHOP           " )
print("="*30)

products = {

    "Music Car    ":50,
    "Cricket Kit  ":83,
    "Flying Toy   ":60,
    "Drone        ":20
}

for key ,value in products.items():
    print(f"{key}  : {value}$")
for i in range (4):
    order = input("Enter the  ITEMS you wanna order : ")

    if order.lower() == "music car":
        bill["Music Car   "] = 50
        total += 50
    elif order.lower() == "cricket kit":
        bill["Cricket Kit "] = 83
        total += 83
    elif order.lower() == "flying toy":
        bill["Flying Toy  "] = 60
        total += 60
    elif order.lower() == "drone":
        bill["Drone       "] = 20
        total += 20
    else :
        print("Sorry this item is not available")
print("="* 30)
print("     YOUR BILL     ")
print("="* 30)

voucher = input("Do you have discount voucher(y/n) :")
if voucher == "y":
    code = input("Enter the code : ")
    if code == "SAVE10":
        total = total - (total * 10)/100
        print("Voucher has Applied successfully!")
    else :
        total = total
else :
    total = total
    
for key ,value in bill.items():
    print(f"{key}  : {value}$")
print()
print(f"Your Total is : {total}$")
  


       