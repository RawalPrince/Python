# Print numbers 1 to 100

for i in range(1,101):
    print(i)
    
print("\n") 
print("-----------------------\n")  
# Print even numbers between 1–50

for i in range(2,51,2):
    print(i)
    
    
    
# Find factorial of a number

num = int(input("Enter a number to find its factorial : "))
factorial = 1

for i in range(1,num+1):
    factorial = factorial * i
    
print("\nFactorial of",num,"is",factorial)


# Reverse a number

num = int(input("\n Enter a number to reverse : "))
rev = 0

while(num > 0):
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
    
print("\nReverse of",num,"is",rev)



# 	Fibonacci series till n terms
n = int(input("\nEnter number of terms in Fibonacci series : "))
a, b = 0, 1
count = 0

if n <= 0:
    print("Please enter a positive integer")
elif n == 1:
    print("Fibonacci series upto",n,":")
    print(a)
else:
    print("Fibonacci series:")
    while count < n:
        print(a)
        nth = a + b
        a = b
        b = nth
        count += 1