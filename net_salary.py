
salary = float(input("Enter your basic salary : "))
tax = 0
Net_Salary = 0
def tax1():
   tax = (salary * 15)/100
   Net_Salary = salary - tax
   return tax , Net_Salary
   
def tax2():
   tax = (salary * 10)/100
   Net_Salary = salary - tax
   return tax , Net_Salary
   
def tax3():
   tax = (salary * 5)/100
   Net_Salary = salary - tax
   return tax , Net_Salary
   
if salary > 50000 :
   tax , Net_Salary = tax1()
elif salary >= 20000 and salary <= 50000:
    tax , Net_Salary = tax2()
else:
    tax , Net_Salary = tax3()

print("$"*30)
print(    "          SALARY SLIP         "     )
print("$"*30)
print()
print(f"Basic Salary : {salary}$")
print(f"Tax          : {tax}$")
print(f"Net Salary   : {Net_Salary}$")

