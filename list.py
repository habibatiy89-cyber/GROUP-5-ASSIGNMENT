#1.Write a Python program to generate and print a list of the first and last 5 elements where the values are square numbers between 1 and 30 (both included). 
squares = [i*i for i in range(1, 31)]
print(squares[:5] + squares[-5:])






#2. Write a Python program to calculate the difference between the two lists.

def list_diff(a, b):
    return list(set(a) - set(b))

print(list_diff([1,2,3,4], [2,4]))








#3.Write a Python program to create a list by concatenating a given list with a range from 1 to n.
#Sample list :
 #['p', 'q']
#n =5
#Sample Output : ['p1', 'q1', 'p2', 'q2', 'p3', 'q3', 'p4', 'q4', 'p5', 'q5']
 
lst = ['p', 'q']
n = 5
result = []

for i in range(1, n+1):
    for item in lst:
        result.append(item + str(i))

print(result)














#4. Write a Python program to convert a list to a list of dictionaries.
#Sample lists:
 #["Black", "Red", "Maroon", "Yellow"], ["#000000", "#FF0000", "#800000", "#FFFF00"]

names = ["Black", "Red", "Maroon", "Yellow"]
codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]

result = []
for i in range(len(names)):
    result.append({"color_name": names[i], "color_code": codes[i]})

print(result)












5. #Write a Python program to move all zero digits to the end of a given list of numbers.
#Expected output:
#Original list:
#[3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
#Move all zero digits to end of the said list of numbers:
#[3, 4, 6, 2, 6, 7, 6, 9, 10, 7, 4, 4, 5, 3, 2, 9, 7, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]

lst = [3,4,0,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]
result = [x for x in lst if x != 0] + [0] * lst.count(0)
print(result)










#6. Write a Python program to round the numbers in a given list, print the minimum and maximum numbers and multiply the numbers by 5. Print the unique numbers in ascending order separated by space.
#Original list: 
#[22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
#Minimum value: 4
#Maximum value: 22
#Result:
#20 25 45 55 60 70 80 90 110

lst = [22.4,4.0,16.22,9.1,11.0,12.22,14.2,5.2,17.5]

rounded = [round(x) for x in lst]
print(min(rounded))
print(max(rounded))

result = sorted(set([x * 5 for x in rounded]))
print(" ".join(str(x) for x in result))








#7.Write a Python program to count the number of lists in a given list of lists.
#Original list:
#[[1, 3], [5, 7], [9, 11], [13, 15, 17]]
#Number of lists in said list of lists:
#4
#Original list:
#[[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]
#Number of lists in said list of lists:
#3
 
def count_lists(lst):
    return len(lst)

print(count_lists([[1,3],[5,7],[9,11],[13,15,17]]))
print(count_lists([[2,4],[[6,8],[4,5,8]],[10,12,14]]))


