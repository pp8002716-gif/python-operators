"""
Python Set
"""

numbers = {10, 20, 30, 40}

print("Set:", numbers)

print("\nCreation")
print(numbers)

print("\nIndexing")
print("Sets do not support indexing.")

print("\nSlicing")
print("Sets do not support slicing.")

print("\nUpdating")

numbers.add(50)
print(numbers)

numbers.update([60, 70])
print(numbers)

numbers.remove(20)
print(numbers)

numbers.discard(100)
print(numbers)

print("\nBuilt-in Methods")

a = {1, 2, 3}
b = {3, 4, 5}

print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference:", a.difference(b))
print("Symmetric Difference:", a.symmetric_difference(b))