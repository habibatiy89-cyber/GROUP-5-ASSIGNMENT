#1. Write a Python program to find the length of a set.
s = {1, 2, 3, 4, 5}
print(len(s))


#2. Write a Python program to add member(s) to a set.

s = {1, 2, 3}
s.add(4)
s.update([5, 6])
print(s)


#3. Write a Python program to remove item(s) from a set.
s = {1, 2, 3, 4, 5}
s.remove(3)
s.discard(10)
print(s)


#4. Write a Python program to find the intersection of two sets.
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
print(s1 & s2)


#5. Write a Python program to find the union of two sets.
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print(s1 | s2)


#6. Write a Python program to find the difference between two sets.
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5}
print(s1 - s2)




#7. Write a Python program to find the maximum and minimum values in a set.
s = {10, 20, 30, 5, 15}
print(max(s))
print(min(s))
