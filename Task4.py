print("Numbers from 1 to 100:")
for number in range(1, 101):
    print(number)
    print("\nCountdown Timer:")
count = 5   
while count > 0:
    print(count)
    count = count - 1
print("Time's up!")
print("\nBreak Example:")

for i in range(1, 11):
    if i == 5:
        break  
    print(i)
print("\nContinue Example:")

for i in range(1, 11):
    if i == 5:
        continue   
    print(i)
print("\nIterating over a string:")
word = "Python"

for letter in word:
    print(letter)
print("\nMultiplication Table of 5:")
number = 5

for i in range(1, 11):
    result = number * i
    print(number, "x", i, "=", result)
print("\nEven numbers from 2 to 20:")

for num in range(2, 21, 2): 
    print(num)
print("\nOdd numbers between 1 and 20:")

for num in range(1, 21):
    if num % 2 != 0:   
        print(num)
print("\nShopping Cart Total Example:")
prices = [100, 250, 75, 50]   
total = 0
for price in prices:
    total = total + price
print("Total amount to pay =", total)
