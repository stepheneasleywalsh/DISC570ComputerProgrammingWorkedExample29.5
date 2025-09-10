myData = []

for n in range(10):
    x = int(input("Give me a natural number: "))
    myData.append(x)

print("Your data is:", myData)
print("I am going to remove the EVEN NUMBERS FROM YOUR DATA")

# I'm going to cheat and make a new list rather than REMOVE
newData = []

for item in myData:
    if not item%2 == 0:
        newData.append(item)

print("Your NEW data is:", newData)
