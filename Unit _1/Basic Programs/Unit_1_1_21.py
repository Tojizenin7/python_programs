print("Calculate your net salary here !!!")
gs=float(input("Enter your gross salary: "))
al=0.1*gs
de=0.03*gs
ns=gs+al-de
print(f"Your net salary is : {ns} (allowances=10% of gross salary) (deductions=3% of gross salary)")

