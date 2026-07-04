print("#" * 30)
print("      WEATHER LOGGING    " )
print("#" * 30)
print()
cities = []
tempreture = []

for i in range(6):
    city = input(f"Enter the name of the city {i + 1} : ")
    tem = float(input(f"Enter the tempreture of {city}: "))
    cities.append(city)
    tempreture.append(tem)

hotest_temp = max(tempreture)
Coldest_temp = min(tempreture)

max = tempreture.index(hotest_temp)
min = tempreture.index(Coldest_temp)

print("="* 35)
print()

print(f"********* Hotest City :  {cities[max] } ({hotest_temp} C)********")
print(f"********* Coldest City:  {cities[min] } ({Coldest_temp} C)*******")
print()
print("="* 35)