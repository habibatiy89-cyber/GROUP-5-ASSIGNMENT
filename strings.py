#1.Write a Python function to get a string made of the first three characters of a specified string. If the length of the string is less than 3, return the original string.
#Sample function and result :
#first_three('ipy') -> ipy
#first_three('python') -> pyt

def first_three(s):
    return s if len(s) < 3 else s[:3]

print(first_three('ipy'))      
print(first_three('python'))   
  

#2.Write a Python program to create a Caesar encryption.
#Note : In cryptography, a Caesar cipher, also known as Caesar's cipher, the shift cipher, Caesar's code or Caesar shift, is one of the simplest and most widely known encryption techniques. It is a type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions down the alphabet. For example, with a left shift of 3, D would be replaced by A, E would become B, and so on. The method is named after Julius Caesar, who used it in his private correspondence



def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

print(caesar_encrypt("ABC xyz", 3))   



#3.Write a Python program to remove duplicate characters from a given string.

def remove_duplicates(s):
    result = ""
    for ch in s:
        if ch not in result:
            result += ch
    return result

print(remove_duplicates("mississippi"))   


#4.Write a Python program to delete all occurrences of a specified character in a given string.
#Sample Output:
#Original string:
#modified string:
#Delete ll occurrences of specified chrcter in given string


def delete_char(s, ch):
    return s.replace(ch, "")

text = "Delete all occurrences of a specified character in a given string"
print(delete_char(text, "a"))



#5.Write a Python program that counts the number of leap years within the range of years. Ranges of years should be accepted as strings.
#Sample Data:
#("1981-1991") -> 2
#("2000-2020") -> 6


def count_leap_years(range_str):
    start, end = map(int, range_str.split("-"))
    count = 0
    for year in range(start, end + 1):
        if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
            count += 1
    return count

print(count_leap_years("1981-1991"))   # 2
print(count_leap_years("2000-2020"))   # 6


#6.Write a Python program to insert space before every capital letter appears in a given word.
#Sample Data:
#("PythonExercises") -> "Python Exercises"
#("Python") -> "Python"
#("PythonExercisesPracticeSolution") -> "Python Exercises Practice Solution"

def add_spaces(s):
    result = ""
    for ch in s:
        if ch.isupper() and result:
            result += " "
        result += ch
    return result

print(add_spaces("PythonExercises"))
print(add_spaces("Python"))
print(add_spaces("PythonExercisesPracticeSolution"))




