# Find sum of list elements

numbers = [10, 20, 30, 40, 50]
total = 0

for num in numbers:
    total += num
    
print("Sum of list elements is:", total)


# Find maximum and minimum in a list

for num in numbers:
    maximum = max(numbers)
    minimum = min(numbers)
    
print("Maximum element is : ",maximum)
print("Minimum element is : ",minimum)


# Remove duplicates from list

original_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = []

for item in original_list:
    if item not in unique_list:
        unique_list.append(item)
    else:
        continue

print("Original List:", original_list)
print("Unique List:", unique_list)


# Sort list without using sort()

unsorted_list = [64, 34, 25, 12, 22, 11, 90]
sorted_list = []

for i in range(len(unsorted_list)):
    min_index = i
    for j in range(i + 1, len(unsorted_list)):
        if unsorted_list[j] < unsorted_list[min_index]:
            min_index = j
    unsorted_list[i], unsorted_list[min_index] = unsorted_list[min_index], unsorted_list[i]

print("Sorted List:", unsorted_list)



# Find second largest element

numbers = [10, 20, 4, 45, 99, 99, 45]
first = second = float('-inf')

for num in numbers:
    if num > first:
        second = first
        first = num
    elif first > num > second:
        second = num

print("Second largest number is:", second)