import math  
employee_name = input("Enter employee name: ")
basic_salary = int(input("Enter basic salary: "))           
bonus_percentage = float(input("Enter bonus percentage: "))  
tax_rate = float(input("Enter tax rate: "))                 
bonus = basic_salary * bonus_percentage / 100
tax = (basic_salary + bonus) * tax_rate / 100
final_salary = basic_salary + bonus - tax
final_salary = math.ceil(final_salary)
sqrt_bonus = math.sqrt(bonus)
print("\n Salary Details")
print(f"Employee Name: {employee_name}")
print(f"Basic Salary: {basic_salary}")
print(f"Bonus: {bonus}")
print(f"Tax: {tax}")
print(f"Final Salary (after tax): {final_salary}")
print(f"Square Root of Bonus: {sqrt_bonus:.2f}")
