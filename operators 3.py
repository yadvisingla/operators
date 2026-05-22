maths = float(input("Enter the marks: "))
sst = float(input("Enter the marks: "))
science = float(input("Enter the marks: "))
english = float(input("Enter the marks: "))
hindi = float(input("Enter the marks: "))

total = maths + sst + science + english + hindi
percentage = (total / 400) * 100

print("Total marks: ", total)
print("Percentage: ", percentage)