print("Welcome to interest calculator!!!")
p=float(input("Enter principal amount: "))
t=float(input("Enter time (in days): "))
r=float(input("Enter rate of interest (in %): "))
i=p*r*t/100
print(f"Your amount of interst on {p:.2f} for {t:.2f} days at {r:.2f}% rate of interst is {i:.2f}")
