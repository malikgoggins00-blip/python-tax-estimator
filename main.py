name = input("Enter your name: ")
gross_income = float(input("Enter your gross income: "))
state_tax_rate = float(input("Enter your state income tax rate (%): "))

federal_tax = gross_income * 0.0945
fica_tax = gross_income * 0.0765
state_tax = gross_income * (state_tax_rate / 100)

estimated_tax = round(federal_tax + fica_tax + state_tax, 2)

print(f"{name}'s estimated tax is ${estimated_tax:.2f} based on a gross income of ${gross_income:.2f}")
