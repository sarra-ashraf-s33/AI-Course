team_m = int(input("Enter number of team members : "))
months = int(input("Enter project duration  : "))
salary = float(input("Enter the salary : "))
cloud_cost = float(input("Enter total cloud cost : "))

cost = team_m * months * salary
subtotal = cost + cloud_cost
vat = subtotal * 0.14
total = subtotal + vat

print("*" * 50)
print(f"Salary Cost: {cost:,.2f}")
print(f"Cloud Cost: {cloud_cost:,.2f}")
print(f"Subtotal: {subtotal:,.2f}")
print(f"VAT: {vat:,.2f}")
print(f"Total Project Cost: {total:,.2f}")
print("*" * 50)
