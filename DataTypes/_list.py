"""
Python List
"""

numbers = [10, 20, 30, 40, 50]

print("List:", numbers)

print("\nCreation")
print(numbers)

print("\nIndexing")
print(numbers[0])
print(numbers[-1])

print("\nSlicing")
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])

print("\nUpdating")
numbers[2] = 300
print(numbers)

print("\nBuilt-in Methods")

numbers.append(60)
print("append:", numbers)

numbers.extend([70, 80])
print("extend:", numbers)

numbers.insert(1, 15)
print("insert:", numbers)

numbers.remove(15)
print("remove:", numbers)

numbers.pop()
print("pop:", numbers)

numbers.sort()
print("sort:", numbers)

numbers.reverse()
print("reverse:", numbers)

print("Count:", numbers.count(20))
print("Index:", numbers.index(30))
print("Length:", len(numbers))