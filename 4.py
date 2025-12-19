# Count vowels in a string

s = input("Enter a string: ")

Vowels = 'aeiouAEIOU'

count = 0

for i in s:
    if i in Vowels:
        count += 1
        
print("Number of vowels in the given string is:", count)


# Check palindrome string

s = input("\nEnter a string: ")

if s == s[::-1]:
    print("The string is palindrome")
else:
    print("The string is not palindrome")
    
    

# Count frequency of each character

s = input("\n Enter a string : ")

freq = {}
for char in s:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
        
for char, count in freq.items():
    print(f"'{char}' : {count}")
    
    

# Reverse words in a sentence

s = input("\n Enter a sentence : ")

words = s.split()
reversed_words = ' '.join(reversed(words))
print("Reversed sentence : ", reversed_words)