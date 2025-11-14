#1. Write a Python program to replace the last value of tuples in a list.
#Sample list: [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
#Expected Output: [(10, 20, 100), (40, 50, 100), (70, 80, 100)]

lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
new_lst = [t[:-1] + (100,) for t in lst]
print(new_lst)








#2. Write a Python program to remove an empty tuple(s) from a list of tuples.
#Sample data: [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
#Expected output: [('',), ('a', 'b'), ('a', 'b', 'c'), 'd']

lst = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d',)]
new_lst = [t for t in lst if t != ()]
print(new_lst)







#3. Write a Python program to sort a tuple by its float element.
#Sample data: [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
#Expected Output: [('item3', '24.5'), ('item2', '15.10'), ('item1', '12.20')]

data = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
sorted_data = sorted(data, key=lambda x: float(x[1]), reverse=True)
print(sorted_data)






#4. Write a Python program to convert a given tuple of positive integers into an integer.
#Original tuple:
#(1, 2, 3)
#Convert the said tuple of positive integers into an integer:
#123
#Original tuple:
#(10, 20, 40, 5, 70)
#Convert the said tuple of positive integers into an integer:
#102040570

t1 = (1, 2, 3)
num1 = int(''.join(map(str, t1)))
print(num1)

t2 = (10, 20, 40, 5, 70)
num2 = int(''.join(map(str, t2)))
print(num2)







#5. Write a Python program to compute the sum of all the elements of each tuple stored inside a list of tuples.
#Original list of tuples:
#[(1, 2), (2, 3), (3, 4)]
#Sum of all the elements of each tuple stored inside the said list of tuples:
#[3, 5, 7]
#Original list of tuples:
#[(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
#Sum of all the elements of each tuple stored inside the said list of tuples:
#[9, -1, 7, 8]

lst1 = [(1, 2), (2, 3), (3, 4)]
sums1 = [sum(t) for t in lst1]
print(sums1)

lst2 = [(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
sums2 = [sum(t) for t in lst2]
print(sums2)









#6.Write a Python program to calculate the average value of the numbers in a given tuple of tuples.
#Original Tuple:
#((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
#Average value of the numbers of the said tuple of tuples:
#[30.5, 34.25, 27.0, 23.25]
#Original Tuple:
#((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))
#Average value of the numbers of the said tuple of tuples:
#[25.5, -18.0, 3.75]

t1 = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
averages1 = [sum(x)/len(x) for x in zip(*t1)]
print(averages1)

t2 = ((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))
averages2 = [sum(x)/len(x) for x in zip(*t2)]
print(averages2)