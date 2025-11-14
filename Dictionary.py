#1. Write a Python script to concatenate the following dictionaries to create a new one.
#Sample Dictionary :
#dic1={1:10, 2:20}
#dic2={3:30, 4:40}
#dic3={5:50,6:60}
#Expected Result :
# {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

from collections import Counter


dic1 = {1:10, 2:20}
dic2 = {3:30, 4:40}
dic3 = {5:50, 6:60}

result = {}
result.update(dic1)
result.update(dic2)
result.update(dic3)

print(result)








#2. Write a Python program to print all distinct values in a dictionary.
#Sample Data :
 #[{"V":"S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"}, {"VII":"S005"}, {"V":"S009"},{"VIII":"S007"}]

#Expected Output : 
#Unique Values: {'S005', 'S002', 'S007', 'S001', 'S009'}

data = [{"V":"S001"}, {"V": "S002"}, {"VI": "S001"},
        {"VI": "S005"}, {"VII":"S005"}, {"V":"S009"},
        {"VIII":"S007"}]

values = set()
for d in data:
    for v in d.values():
        values.add(v)

print(values)








#3. Unique Values: {'S005', 'S002', 'S007', 'S001', 'S009'}
#Write a Python program to combine two dictionary by adding values for common keys.
#d1 = {'a': 100, 'b': 200, 'c':300}
#d2 = {'a': 300, 'b': 200, 'd':400}
#Sample output: 
#Counter({'a': 400, 'b': 400, 'd': 400, 'c': 300})
#P.S: use counter class from the collections module

#from collections import Counter

d1 = {'a':100, 'b':200, 'c':300}
d2 = {'a':300, 'b':200, 'd':400}

result = Counter(d1) + Counter(d2)
print(result)






#4. Write a Python program to get the top three items in a shop.
#Sample data: 
#{'item1': 45.50, 'item2':35, 'item3': 41.30, 'item4':55, 'item5': 24}

#Expected Output:
#item4 55
#item1 45.5
#item3 41.3

data = {'item1':45.50, 'item2':35, 'item3':41.30, 'item4':55, 'item5':24}

top_three = sorted(data.items(), key=lambda x: x[1], reverse=True)[:3]

for item, price in top_three:
    print(item, price)








#5. Write a Python program to filter a dictionary based on values.
#Original Dictionary:
#{'Cierra Vega': 175, 'Alden Cantrell': 180, 'Kierra Gentry': 165, 'Pierre Cox': 190}
#Marks greater than 170:
#{'Cierra Vega': 175, 'Alden Cantrell': 180, 'Pierre Cox': 190}
data = {'Cierra Vega':175, 'Alden Cantrell':180,
        'Kierra Gentry':165, 'Pierre Cox':190}

result = {k:v for k,v in data.items() if v > 170}
print(result)

#6. Write a Python program to extract a list of values from a given list of dictionaries.
#Original Dictionary:
#[{'Math': 90, 'Science': 92}, {'Math': 89, 'Science': 94}, {'Math': 92, 'Science': 88}]
#Extract a list of values from said list of dictionaries where subject = Science
#[92, 94, 88]
#Original Dictionary:
#[{'Math': 90, 'Science': 92}, {'Math': 89, 'Science': 94}, {'Math': 92, 'Science': 88}]
#Extract a list of values from said list of dictionaries where subject = Math
#[90, 89, 92]

data = [{'Math':90, 'Science':92},
        {'Math':89, 'Science':94},
        {'Math':92, 'Science':88}]

result = [d['Science'] for d in data]
print(result)

data = [{'Math':90, 'Science':92},
        {'Math':89, 'Science':94},
        {'Math':92, 'Science':88}]

result = [d['Math'] for d in data]
print(result)
