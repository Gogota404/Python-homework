sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[:10])
print(sentence[-10:])
new_sentence = sentence.replace("interesting", "powerful")
print(new_sentence.upper())
print(new_sentence.lower())






name = input("Enter your name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
favorite_language = input("Enter your favorite programming language: ")
hobby = input("Enter your hobby:") 

print("========== MY PROFILE ==========\n")
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}\n")
print("================================")
