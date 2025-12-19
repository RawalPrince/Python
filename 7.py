# Function to check prime number

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False

    return True


num = int(input("Enter a number: "))

if is_prime(num):
    print(num, "is a PRIME number")
else:
    print(num, "is NOT a prime number")
    
    
#Function to calculate factorial

def factorial(n):
    
    if  n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
    
num1 = int(input("\nEnter a number to find its factorial : "))
    
print("Factorial of",num,"is",factorial(num))




# Function to return square & cube of number

def square_and_cube(n):
    square = n ** 2
    cube = n ** 3
    return square, cube

num2 = int(input("\nEnter a number to find its square and cube : "))
sq, cu = square_and_cube(num2)

print("Square of",num2,"is",sq)
print("Cube of",num2,"is",cu)



# Function to count vowels in string

def count_vowels(s):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

s = input("Enter a string: ")
vowel_count = count_vowels(s)
print("Number of vowels in the given string is:", vowel_count)