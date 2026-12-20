Weight = int(input("Enter your weight in kilograms: "))
Height = float(input("Enter your height in meters: "))

BMI = Weight / (Height ** 2)

if BMI < 19:
    print("You are underweight.")
elif 19 <= BMI <= 25:    
    print("You have a normal weight.")
elif BMI > 25:               #აქ ასევე შეგვიძლია else გამოვიყენოთ
    print("You are overweight.")



Num1 = float(input("Enter the first number: "))
Num2 = float(input("Enter the second number: "))
operator = input("Enter an operator (+, -, *, /,//, %, **): ")

if operator == "+":
    result = Num1 + Num2
elif operator == "-":
    result = Num1 - Num2
elif operator == "*":
    result = Num1 * Num2
elif operator == "/":
    result = Num1 / Num2
elif operator == "//":
    result = Num1 // Num2
elif operator == "%":
    result = Num1 % Num2
elif operator == "**":
    result = Num1 ** Num2
else:
    result = "Invalid operator"

print("Result:", result)





Num1 = int(input("Enter the first number: "))
Num2 = int(input("Enter the second number: "))
Num3 = int(input("Enter the third number: "))

if Num1 == Num2 or Num1 == Num3 or Num2 == Num3:
    print("Enter different numbers.")
else:
    Largest = Num1
    if Num2 > Largest:
        Largest = Num2
    if Num3 > Largest:
        Largest = Num3
    print("The largest number is:", Largest)
