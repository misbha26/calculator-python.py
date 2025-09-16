# Simple python calculator
#Take input from the user
num1 = float(input("Enter forst number:"))
num2 = float(input("Enter second number:"))
# Display results
print("\nResults:")
print(f"{num1} + {num2} = { num1 + num2}")
print(f"{num1} - {num2} = {num1 -num2}")
print(f"{num1} * {num2} = {num1 * num2}")
# Handle division carefully
if num2 != 0:
	print(f"{num1}  /  {num2}  =  {num1 / num2}")
else:
	print(" Division not possible( cannot divide by zero)")