"""print("Hello, World!")
Myself=("I am Maryam Ayub.I am 17 years old.I have just given intermediate exams.And now i am preparing python language for my 1st semester.")
print(Myself)
name="maryam" 
age=17
favorite_number=2
is_student=True
print(name)
print(age)
print(favorite_number)
print(is_student)
age = input("what is your age?")
print(age)
name=input("what is your name?")
age=input("what is your age?")
print("hello",name)
print("you are",age,"years old")
grade = int(input("in which grade are you?"))
print(grade+1)
num=int(input("enter a number :"))
print(num+10)
num=int(input("enter a number:"))
print(num*2)
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
print(num1+num2)
num1=int(input("enter a number:"))
num2=int(input("enter a number"))
print(num1+num2,num1-num2,num1*num2)
num1=int(input("enter a number:"))
num2=int(input("enter a numnber:"))
print((num1+num2)/2)
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
if num1>num2:
    print(num1)
if num2>num1:
     print(num2)
if num1==num2:
     print("both numbers are equal")
num=int(input("enter a number:"))
if num>0:
    print("positive")
if num<0:
    print("negative")
if num==0:
    print("zero")
num=int(input("enter a number:"))
if num%2==0:
    print("even")
if num%2!=0:
    print("odd")
age=int(input("enter your age:"))
if age>=18:
    print("adult")
elif age>=13:
    print("teenager")
else:
    print("child")
marks=int(input("enter marks:"))
if marks>=80:
    print("A")
elif marks>=60:
    print("B")
elif marks>=40:
    print("C")
else:
    print("FAIL")
num=int(input("enter a number:"))
if num>100:
    print("larger")
elif num>=50:
    print("medium")
else:
    print("small")
num=int(input("enter a number:"))
if num%3==0 and num%5 == 0:
    print("Both")
elif num%3==0 and num%5!=0:
    print("Three")
elif num%3!=0 and num%5==0:
    print("Five")
else:
    print("neither")
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
num3=int(input("enter a number:"))
if num1>num2 and num1>num3:
    print(num1)
elif num2>num1 and num2>num3:
    print(num2)
else:
    print(num3)
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
num3=int(input("enter a number:"))
if num1>num2 and num1>num3:
    print("largest:",num1)
elif num2>num1 and num2>num3:
    print("largest:",num2)
elif num3>num1 and num3>num2:
    print("largest:",num3)
elif num1==num2 and num1>num3 and num2>num3:
    print("Largest numbers are equal")
elif num1==num3 and num1>num2 and num3>num2:
    print("Largest numbers are equal")
elif num2==num1 and num2==num3:
    print("Largest numbers are equal")
elif num2==num3 and num2==1:
    print("Largest numbers are equal")
for i in range(0,11):
    print(i)
for i in range(5,11):
    print(i)
for i in range(1,6):
    print("hello")
for i in range(1,11):
    if i%2==0:
         print(i)
num=int(input("enter a number:"))
for i in range(1,11):
    print(num*i)
num=int(input("Enter a Number:"))
for i in range(1,num+1):
    print(i)
num=int(input("Enter a Number:"))
for i in range(1,num+1):
    if i%3==0:
        print(i)
num=int(input("enter a number:"))
for i in range(1,num+1):
    if i%2==0:
        print(i)
num=int(input("enter a number:"))
total=0
for i in range(1,num+1):
    total=total+i
print(total)
num=int(input("enter a number:"))
total=1
for i in range(1,num+1):
    total=total*i
print(total)
num=int(input("enter a number:"))
counter=0
for i in range(1,num+1):
    if i % 2 == 0:
        counter =counter+1
print(counter)
num=int(input("enter a number:"))
total=0
for i in range(1,num+1):
    if i%2==0:
        total=total+i
print(total)
num=int(input("enter a number:"))
counter=0
for i in range(1,num+1):
    if i%2!=0:
       counter=counter+1
print(counter)
i=1
while i<=10:
    print(i)
    i=i+1
i=2
while i<=10:
    print(i)
    i=i+2
i=10
while i>=1:
    print(i)
    i=i-1
num=int(input("enter a number:"))
i=1
while i<=num:
    print(i)
    i=i+1
num=int(input("enter a number:"))
i=num
while i>=1:
    print(i)
    i=i-1
num=int(input("enter a number:"))
i=1
while i<=num:
    if i%2==0:
        print(i)
    i=i+1
num=int(input("enter a number:"))
i=1
while i<=num:
    if i%2!=0:
        print(i)
    i=i+1
num=int(input("enter a number:"))
i=1
total=0
while i<=num:
    total=total+i
    i=i+1
print(total)
num=int(input("enter a number:"))
i=1
while i<=10:
    print(num,"*",i,"=",num*i)
    i=i+1
num=int(input("enter a number:"))
i=1
while i<=num:
    if i%2==0:
        print(i,"EVEN")
    if i%2!=0:
        print(i,"ODD")
    i=i+1
num=int(input("enter a number:"))
i=1
counter=0
while i<=num:
    if i%2==0:
        counter=counter+1
    i=i+1
print(counter)
num=int(input("enter a number:"))
i=1
counter=0
while i<=num:
    if i%2!=0:
        counter=counter+1
    i=i+1
print(counter)
num=int(input("enter a number:"))
i=1
total=0
while i<=num:
    if i%2==0:
        total=total+i
    i=i+1
print(total)
num=int(input("enter a number:"))
i=1
total=0
while i<=num:
    if i%2!=0:
        total=total+i
    i=i+1
print(total)
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
num3=int(input("enter a number:"))
num4=int(input("enter a number:"))
num5=int(input("enter a number:"))
if num1>num2 and num1>num3 and num1>num4 and num1>num5:
    print("largest number:",num1)
if num2>num1 and num2>num3 and num2>num4 and num2>num5:
    print("largest number:",num2)
if num3>num1 and num3>num2 and num3>num4 and num3>num5:
    print("largest number:",num3)
if num4>num1 and num4>num2 and num4>num3 and num4>num5:
    print("largest number:",num4)
if num5>num1 and num5>num2 and num5>num3 and num5>num4:
    print("largest number:",num5)
name="maryam"
age=17
grade=13
print("my name is",name,"and my age is",age,"and i am in grade",grade)
i=1
count=0
while i<=5:
    num=int(input("enter a number:"))
    if num>0:
        count=count+1
    i=i+1
print("positive numbers:",count)
i=1
even_count=0
odd_count=0
while i<=5:
    num=int(input("enter a number:"))
    if num%2==0:
        even_count=even_count+1
    if num%2!=0:
        odd_count=odd_count+1
    i=i+1
print("even numbers:",even_count)
print("odd numbers:",odd_count)
i=1
total=0
while i<=5:
    num=int(input("enter a number:"))
    if num%2==0:
        total=total+num
    i=i+1
print("sum of even numbers:",total)
i=1
count=0
while i<=5:
    num=int(input("enter a number:"))
    if num>10:
        count=count+1
    i=i+1
print("numbers greater than 10=",count)
i=1
total=0
while i<=5:
    num=int(input("enter a number:"))
    total=total+num
    i=i+1
print(total)
i=1
total=0
while i<=5:
    num=int(input("enter a number:"))
    if num%2!=0:
        total=total+num
    i=i+1
print(total)
i=1
num=int(input("enter a number:"))
largest=num
while i<=4:
    num=int(input("enter a number:"))
    if num>largest:
        largest=num
    i=i+1
print(largest)
name="Maryam"
print(name[1])
print(name[4])
name = "Maryam"
print(name[0:4])
name = "Maryam"
print(name[-5:-2])
name = "Maryam"
print(name[::2])
word="python"
print(word.upper())
word = "HeLLo WoRLD"
print(word.lower())
name = "   Maryam Khan   "
print(name.strip())
text = "I love Java"
print(text.replace("Java","Python"))
text="i love python"
print(text.find("love"))
text = "banana"
print(text.find("n"))
print(text.count("a"))
text = "I love Python"
print("Python" not in text)
text = "I love Python"
print(text.startswith("love"))
text = "I love Python"
print(text.endswith("love"))
text = "Python is very easy"
words=text.split()
print(words[3])
text = "I love Python programming"
words = text.split()
print(len(words))
words = ["Python", "is", "easy"]
text = "-".join(words)
print(text)
text="i love cats"
new_text=text.replace("cats","myself")
print(new_text)
text = "hello world in python is crazy"
print(text.capitalize())
text = "python is very easy to learn"
print(text.title())
text = "PyThOn Is FuN"
print(text.swapcase())
name="ali"
age="18"
print(f"My name is {name} and my age is {age}")
name = "Ali"
age = 18
print(f"Next year, {name} will be {age + 1} years old.")
name="SARA"
age=20
country="pakistan"
print(f"My name is {name}, my age is {age},and i live in {country}")
name="Maryam"
marks=85
total=100
print(f"{name} scored {marks} out of {total}")
price="500"
quantity="3"
print(f"the total cost is {500*3}")
price = 250
quantity = 4
print(f"The total cost is {price*quantity}")
name = "Maryam"
marks = 85
total = 100
print(f"{name} scored {marks} out of {total}")
item="notebook"
price=120
quantity=3
print(f"I bought {quantity} {item} for {price*quantity}")
name = "Sara"
age = 20
country = "Pakistan"
print(f"{name} is {age} years old and lives in {country}.")
product = "Pen"
price = 50
quantity = 6
discount = 20
print(f"{quantity} {product} cost {price*quantity} before discount and {price*quantity-discount} after discount")
name = "Ali"
math = 85
english = 75
science = 90
print(f"{name} got an average of {(math+english+science)/3} marks")
item = "Burger"
price = 350
quantity = 2
tax = 50
print(f"{quantity} {item} cost {price*quantity} and the total bill with tax is {price*quantity+tax}")
name = "Ayesha"
math = 80
english = 70
computer = 90
print(f"{name} got {math+english+computer} total marks and {(math+english+computer)/(300)*(100)} percentage")
fruits=["Apple","Banana","Mango","Orange"]
print(fruits[2])
numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[4])
colors = ["Red", "Blue", "Green", "Yellow", "Black"]
print(colors[2])
students = ["Ali", "Sara", "Ahmed", "Ayesha"]
print(students[-1])
animals = ["Cat", "Dog", "Rabbit", "Horse", "Lion"]
print(animals[1:4])
numbers = [5, 10, 15, 20, 25, 30]
print(numbers[3:6])
fruits = ["Apple", "Banana", "Mango", "Orange"]
fruits[1]="Grapes"
print(fruits)
colors = ["Red", "Blue", "Green"]
colors.append("yellow")
print(colors)
fruits = ["Apple", "Banana", "Mango", "Orange"]
fruits.remove("Mango")
print(fruits)
numbers = [10, 20, 30, 40, 50]
numbers.pop(4)
print(numbers
numbers = [10, 20, 30, 40, 50]
len(numbers)
print(len(numbers))
fruits = ["Apple", "Banana", "Mango", "Orange"]
len(fruits)
print(len(fruits))
numbers = [10, 20, 30, 40, 50]
print(numbers[-1:-6:-1])
numbers = [10, 20, 30, 40, 50]
print(numbers[::-1])
numbers = [10, 20, 30, 40, 50]
numbers[2]=100
print(numbers)
numbers = [5, 10, 15, 20, 25]  
numbers.append(30)     
numbers.remove(10)
print(numbers)
numbers = [10, 20, 30, 40, 50]
numbers.pop(2)
print(numbers)
numbers = [10, 20, 30, 40, 50]
numbers.insert(2,25)
print(numbers)
numbers = [10, 20, 30, 40, 50]
print(30 in numbers)
print(60 in numbers)
fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Mango" in fruits)
fruits = ["Apple", "Banana", "Mango", "Orange"]   
print("Grapes" not in fruits)
numbers = [10, 20, 30, 40, 50]
print(sum(numbers))
numbers = [10, 20, 30, 40, 50]
print(max(numbers))
numbers = [10, 20, 30, 40, 50]
print(min(numbers))
numbers = [10, 20, 30, 40, 50]
print(sum(numbers)/len(numbers))
numbers = [5, 10, 15, 20, 25]
numbers.append(30)
print(numbers)
numbers.remove(10)
print(numbers)
print(sum(numbers))
students = ["Ali", "Sara", "Ahmed", "Ayesha"]
students.append("Maryam")
print(students)
students[1] = "Sana"
print(students)
students.remove("Ahmed")
print(students)
numbers = [10, 20, 30, 40, 50] 
numbers.append(60)   
print(numbers)
numbers[1]=25
print(numbers)
numbers.remove(40)
print(numbers)
print(sum(numbers))
fruits=("Apple", "Banana", "Mango", "Orange")
print(fruits[2])
colors = ("Red", "Blue", "Green", "Yellow", "Black")  
print(colors[-1])
numbers = (10, 20, 30, 40, 50)    
print(numbers[1:4])
numbers = (10, 20, 30, 40, 50) 
print(len(numbers))
fruits = ("Apple", "Banana", "Mango", "Orange")
print("Mango" in fruits)
colors = ("Red", "Blue", "Green", "Yellow")
print("Black" not in colors)
fruits = ("Apple", "Banana")
colors = ("Red", "Blue")
fruits_colors=fruits+colors
print(fruits_colors)
colors = ("Red", "Blue")
result=colors*3
print(result)
numbers = (5, 10, 5, 20, 5, 30)
print(numbers.count(5))
fruits = ("Apple", "Banana", "Mango", "Orange")
print(fruits.index("Mango"))
student = ("Ali", 18, "Economics")
name,age,field=student
print(name)
print(age)
print(field)
numbers = (10, 20, 30, 40, 50)
first,last,*middle=numbers
print(first)
print(*middle)
print(last)
#a number is even or odd.
number=8
if number%2==0:
    print("EVEN")
else:
    print("ODD")
#a student is pass or fail
marks=80
if marks>=40:
    print("student passed")
else:
    print("student failed")
#a number is positive, negative.
number=int(input("enter a number:"))
if number>0:
    print("positive")
else:
    print("negative")
# find the greater of two numbers.
num1=int(input("enter a number:"))
num2=int(input("enter a number:"))
if num1>num2:
    print("greater number is:",num1)
else:
    print("greater number is:",num2)
# a character is a vowel or consonant.
char=input("enter character:")
if char in ["a","e","i","o","u"]:
    print("vowels")
else:
    print("consonant")"""


"""import os
import shutil
downloads_path =os.path.join(os.path.expanduser("~"),"Downloads")
print(downloads_path)
folders = ["Documents", "Images", "Videos", "Installers", "Archives"]

for folder in folders:
    folder_path = os.path.join(downloads_path, folder)

    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

print("Folders created successfully!")
files = os.listdir(downloads_path)

for file in files:
    file_path = os.path.join(downloads_path, file)

    if os.path.isfile(file_path):
        print(file)
for file in files:
    extension = os.path.splitext(file)[1].lower()
    print(file, "---->", extension)
categories = {
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Installers": [".exe", ".msi"],
    "Archives": [".zip", ".rar", ".7z"]
}

for file in files:
    extension = os.path.splitext(file)[1].lower()

    for folder, extensions in categories.items():
        if extension in extensions:
            print(file, "belongs to", folder)
for file in files:
    file_path = os.path.join(downloads_path, file)

    if os.path.isfile(file_path):
        extension = os.path.splitext(file)[1].lower()

        for folder, extensions in categories.items():
            if extension in extensions:
                destination = os.path.join(downloads_path, folder, file)
                shutil.move(file_path, destination)
                print(file, "moved to", folder)
                break
print("\nYour Downloads folder has been organized successfully!")"""
import os
import shutil
from datetime import datetime


# 1. Locate the Downloads folder
downloads_path = os.path.join(
    os.path.expanduser("~"), "Downloads"
)

# 2. Create the history file path
history_path = os.path.join(downloads_path, "history.txt")


# 3. Define file categories and extensions
categories = {
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Installers": [".exe", ".msi"],
    "Archives": [".zip", ".rar", ".7z"]
}


# 4. Dry-run option
# True = Preview only
# False = Actually move files

DRY_RUN = False


# 5. Create category folders if they don't exist
for folder in categories:

    folder_path = os.path.join(downloads_path, folder)

    if not os.path.exists(folder_path):

        if not DRY_RUN:
            os.mkdir(folder_path)

        else:
            print("Would create folder:", folder)


# 6. Initialize file counters
counts = {folder: 0 for folder in categories}


# 7. Get all items from Downloads
files = os.listdir(downloads_path)


# 8. Check and organize each file
for file in files:

    file_path = os.path.join(downloads_path, file)

    # Skip folders
    if not os.path.isfile(file_path):
        continue

    # Skip history file
    if file == "history.txt":
        continue

    # Get file extension
    extension = os.path.splitext(file)[1].lower()

    # Find the matching category
    for folder, extensions in categories.items():

        if extension in extensions:

            destination_folder = os.path.join(
                downloads_path, folder
            )

            destination = os.path.join(
                destination_folder, file
            )

            # Prevent overwriting existing files
            if os.path.exists(destination):
                print("Skipped duplicate:", file)
                break

            if DRY_RUN:

                print("Would move:", file, "->", folder)

            else:

                # Move the file
                shutil.move(file_path, destination)

                # Get current date and time
                timestamp = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                # Record movement in history.txt
                with open(history_path, "a") as history:

                    history.write(
                        f"{timestamp} | {file} | Moved to {folder}\n"
                    )

                print("Moved:", file, "->", folder)

            counts[folder] += 1

            break


# 9. Display final summary
print("\n========== SUMMARY ==========")

for folder, count in counts.items():

    print(folder, ":", count, "files")


# 10. Display completion message
if DRY_RUN:

    print("\nPreview completed. No files were moved.")
    print("Set DRY_RUN = False to organize files.")

else:

    print("\nDownloads folder organized successfully!")
    print("Movement history saved in history.txt")
















    


   
















