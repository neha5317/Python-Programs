bill ={}
total = 0
print("="*30)
print("         FOOD MENU           " )
print("="*30)

menu = {

    "Burger" :5,
    "Pizza "  :8,
    "Pasta "  :6,
    "Soda  "   :2
}

for key ,value in menu.items():
    print(f"{key}  : {value}$")
while True:
    order = input("Enter the  Food ITEMS you wanna order (done for exit) : ")

    if order.lower() == "burger":
        bill["Burger"] = 5
        total += 5
    elif order.lower() == "pizza":
        bill["Pizza "] = 8
        total += 8
    elif order.lower() == "pasta":
        bill["Pasta "] = 6
        total += 6
    elif order.lower() == "soda":
        bill["soda  "] = 2
        total += 2
    elif order.lower() == "done":
        break
    else :
        print("Sorry this item is not available")
print("="* 30)
print("     YOUR BILL     ")
print("="* 30)
for key ,value in bill.items():
    print(f"{key}  : {value}$")
print(f"Your Total is : {total}$ ")

       