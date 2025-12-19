# Count word frequency in a sentence

s = input("Enter a sentence: ")

words = s.split()

freq = {}

for i in words:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for i in freq:
    print(i,":",freq[i])
    
    
    
# Merge two dictionaries

dict = {"key1":"value1",
        "key2":"value2",
        "key3":"value3"}

dict2 = {"key4":"value4",
         "key5":"value5",
         "key6":"value6"}

dict.update(dict2)
print("\n")
print(dict)



# Find common elements between two lists using set

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

set1 = set(list1)
set2 = set(list2)
print("\n")
print(set1 & set2)



# 	Student marks dictionary → find topper

marks = {"A": 95, "B": 85, "C": 75, "D": 65, "E": 55}

topper = max(marks, key=marks.get)

print("\nTopper is:", topper)

print("\n")