num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print(f"The factorial of {num} is {factorial}")







for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i} x {j} = {i * j}")
    print() 
 
 

 





service_cost = 50
remaining_amount = service_cost

print(f"Service cost: {service_cost} GEL")

while remaining_amount > 0:
    inserted_amount = int(input("Please insert a banknote (5, 10 or 20 GEL): "))

    if inserted_amount != 5 and inserted_amount != 10 and inserted_amount != 20:
        print("Invalid banknote. Please insert 5, 10 or 20 GEL.")
        continue

    remaining_amount -= inserted_amount

    if remaining_amount > 0:
        print(f"Remaining amount: {remaining_amount} GEL")

change = 0 - remaining_amount

print(f"Your change is {change} GEL.")





