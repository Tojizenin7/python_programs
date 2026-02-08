print("Welcome to digital storage unit converter!!!")
b=float(input("Enter memory storage in bytes to get converted in KB,MB and GB: "))
kb=b/1000
mb=kb/1000
gb=mb/1000
print(f"{b}bytes = {kb:.3f}KB")
print(f"{b}bytes = {mb:.3f}MB")
print(f"{b}bytes = {gb:.5f}GB")
