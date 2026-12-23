#1
for num in range(1, 6):
    if num % 2 == 0:
        print(f"Number {num} is even.")
    else:
        print(f"Number {num} is odd.")

#2
tickers = ["AAPL", "GOOG", "AAPL", "MSFT", "GOOG", "AAPL"]
freq = {}

for ticker in tickers:
    freq[ticker] = freq.get(ticker, 0) + 1
print(freq)       

#3
logs = [("R01", 15), ("R02", 18)]
for roll, score in logs:
    if score >= 16:
        print(score)

#4
prices = {"tea": 50, "bread": 90}
cart = ["tea", "butter", "bread"]
subtotal = 0
missing = []
for item in cart:
    if item in prices:
        subtotal += prices[item]
    else:
        missing.append(item)
print("Subtotal:", subtotal)
print("Missing items:", missing)

#5
data = [10, 20, 30, 40]  
running_total = 0
for value in data:
    running_total += value
    print(f"Added {value}. Running total is {running_total}.")
print("-" * 30)
print(f"Total Sum: {running_total}")
#6
student_names = ["Ram", "Hari", "Sita"]
print("  Email Greetings Generated ")
for name in student_names:
    print(f"Hi {name}, your course approval is ready!")
#7
page_counts = [45,30,50,40]    
print("Book Chapter Summary")
for count in page_counts:
    print(f'Chapter {count} has {page_counts} pages')
#8

numbers = [10,20,10,30,10,40,50]
target = 10
count = 0
for num in numbers:
    if num == target:
        count += 1
print(count)
#9
number = 11
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
#10
lst = [3, 2, 1, 4, 5]
reversed_lst = []
for i in range(len(lst) - 1, -1, -1):
    reversed_lst.append(lst[i])
print(reversed_lst) 
#11
even_sum = 0
odd_sum = 0

for num in range(1, 101):
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num
print("Even sum:", even_sum)
print("Odd sum:", odd_sum)
#12
lst = [1, 2, 3, 4]
for item in lst:
    if item in (1, 4):
        print(item)
#13
text = "Hello World"
vowels = "aeiouAEIOU"
result = ""
for ch in text:
    if ch not in vowels:
        result += ch
print(result)
#14
text = "Loops are Fun"
vowels_set = set("aeiouAEIOU")
vowels = 0
consonants = 0

for ch in text:
    if ch.isalpha():
        if ch in vowels_set:
            vowels += 1
        else:
            consonants += 1

print(f"vowels: {vowels}")
print(f"consonants: {consonants}")
#15
lst=[1,2,3,4,5]
even=[]
odd=[]
for num in lst:
    if num%2==0:
        even.append==0
    else:
        odd.append==0
print('ODD:',odd)
print('EVEN:',even)
#16
total = 0
for num in range(3, 100):
    if num % 3 == 0 or num % 5 ==0 :
        total += num
print(total)
#17
list=[1,2,3,4,"a","b"]
ints = []
strs = []
for item in lst:
    if isinstance(item, int) and not isinstance(item, bool):
        ints.append(item)
    elif isinstance(item, str):
        strs.append(item)

print('ints:',ints)
print('strs:',strs)
#18
text = input("Enter a string: ")
digits = 0
letters = 0
for ch in text:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        letters += 1
print("Letters:", letters)
print("Digits:", digits)
'''
#19
valid_user = "ram"
valid_pin = 123
max_attempts = 3
logged_in = False

for attempt in range(1, max_attempts + 1):
    username = input("Username: ")
    pin = int(input("PIN: "))

    if username == valid_user and pin == valid_pin:
        print("Login successful!")
        logged_in = True
        break

    remaining = max_attempts - attempt
    if remaining > 0:
        print(f"Invalid credentials. {remaining} attempt(s) remaining.")

if not logged_in:
    print("Account blocked.")
'''    
#20
num=int(input("enter the number"))
for i in range(1):
    if num%2==0:
        print('its even')
    else:
        print('its odd')

#21
n = int(input("Enter a non-negative integer: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(factorial)
#22
lst=[1,2,3,4]
for item in lst:
    if item in (1,2):
        print(item)
#23
start, end = 1, 20
odd_sum = 0
for num in range(start, end + 1):
    if num % 2 != 0:
        odd_sum += num

print(odd_sum)
#24
start,end =1,20
even_sum=0
for num in range(start,end+1):
    if num%2==0:
        even_sum+=num
print(even_sum)        
#25
text = "Python for loop practice"
spaces = 0
for ch in text:
    if ch == " ":
        spaces += 1
print(spaces)
#26
lst = [1, 2, 3, 4]
cubes = []
for num in lst:
    cubes.append(num ** 3)
print(cubes)

#27
a = "programming"
reversed_a = ""
for ch in a:
    reversed_a = ch + reversed_a
print(reversed_a)

#28
for i in range(50):
    print(i, end=" ")
    if i == 7:
        break
print()

#29
text = "Python"
for ch in text:
    print(ch, end=" ")
print()

#30
a = ["ram", "shyam"]
output = []
for name in a:
    output.append(f"Hello!{name}")
print(" ".join(output))

#31
for num in range(105, 6, -7):
    print(num, end=" ")
print()

#32
nums = [1, 2, 3, 4, 5]
squares = []
for num in nums:
    squares.append(num ** 2)
print(squares)

#33
lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
positives = []
for num in lst1:
    if num > 0:
        positives.append(num)
print(positives)

#34
lst = [0, 1, 2, 3, 4, 5, 6]
for num in lst:
    if num == 3 or num == 6:
        continue
    print(num, end=" ")
print()

#35
bad_chars = [";", ":", "!", "*"]
text = "py;th* o:n ! ;py * t*h:o !n"
cleaned = ""
for ch in text:
    if ch not in bad_chars and ch != " ":
        cleaned += ch
print(cleaned)