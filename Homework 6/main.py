numbers = [2, 3, 4, 5, 6]
total = 0
count = 0

for i in numbers:
    total += i
    count += 1

print(total)

average = total / count

print(average)




lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
unique_lst = []

for i in lst:
    for j in unique_lst:
        if i == j:
            break

    else:
        unique_lst.append(i)

print(unique_lst)





import random



r_numbers = []

for i in range(20):
    r_numbers.append(random.randrange(-50, 50))



even_numbers = []

for i in r_numbers:
    if i % 2 == 0:
       even_numbers.append(i)



print(r_numbers)
print(even_numbers)









persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]





while True:

    name = input("Enter name: ")

    if name == "stop":
        break

    stp_program = False


    
    for person in persons:

        if person[0] == name:

            while True:
                surname = input("Enter surname: ")
                if surname == "stop":
                    stp_program = True
                    break

                if person[1] == surname:
                    print("Age:", person[2])
                    break
                else:
                    print("Surname not found")
            break

    else:
        print("Name not found")

    if stp_program:
        break


