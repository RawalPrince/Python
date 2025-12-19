#check if number is positive or negative
num = float(input("Enter a number : "))

if num > 0:
    print("Number is positive")
elif num < 0:
    print("Number is negative")
else:
    print("Number is zero\n")
    
    
# Find largest of 3 numbers

num1 = float(input("\nEnter first number : "))
num2 = float(input("Enter second number : "))
num3 = float(input("Enter third number : "))

if (num1 >= num2) and (num1 >= num3):
    print("\nlargest = ",num1)
elif (num2 >= num1) and (num2 >= num3):
    print("\nlargest = ",num2)
else:
    print("\nlargest = ",num3)
    
    
    
# Check leap year

year = int(input("\nEnter a year : "))

if (year % 400 == 0) or ((year % 4 == 0) and (year % 100 != 0)):
    print("\n",year,"is a leap year")
else:
    print("\n",year,"is not a leap year")
    
    
    
    
#Grade system:
#	•	≥90 → A
#	•	≥75 → B
#	•	≥60 → C
#	•	Else → Fail

marks = float(input("\nEnter your marks : "))

if marks >= 90:
    print("\nYour grade is A")
elif marks >= 75:
    print("\nYour grade is B")
elif marks >= 60:
    print("\nYour grade is C")
else:
    print("\nYou have failed")
