leg1 = int(input("Enter the length of the first leg: "))
leg2 = int(input("Enter the length of the second leg: "))

hypotenuse = (leg1**2 + leg2**2)**0.5
area = 0.5 * leg1 * leg2

print(f"Hypotenuse: {hypotenuse}")
print(f"Area: {area}")





seconds_1 = int(input("Enter the number of seconds: "))
hours = seconds_1 // 3600
minutes = (seconds_1 % 3600) // 60
seconds = seconds_1 % 60

print(f"{hours} hours, {minutes} minutes, {seconds} seconds")