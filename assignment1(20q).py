# 1. Write a python program to sum of the first n positive integers

n = int(input("Enter a value:- "))
s = n*(n+1)/2
print("the sum of positive integer is:- ", s)

# 2. Write a Python program to count occurrences of a substring in a string.
string = "Hello python Hello python"
substring = "Hello"
count = string.count(substring)
print(count)

# 3. Write a Python program to count the occurrences of each word in a given sentence.
text =  "python is easy language. python is greate full language. python was highlevel language."
count = text.count("python")
print("counting of word repeat in sentence:- ", count)

# # method2

sentence = input("Enter a sentence: ")
words = sentence.split()
for word in words:
    print(word, ":", words.count(word))

# 4. Write a Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
s1 = input("Enter anything :- ")
s2 = input("Enter anything again :- ")
print(s2[:2] + s1[2:], s1[:2] + s2[2:])

# 5. Write a Python program to add 'ing' at the end of a given string (length should be at least 3).
# If the given string already ends with 'ing' then add 'ly' instead If the string length of the given
# string is less than 3, leave it unchanged

string = input("Enter  string:- ")
if len(string)<3:
        print(string)
elif string[-3]=="ing":
        print(string +"ly")
else :
        print(string +"ing")


# 6. Write a Python program to find the first appearance of the substring 'not' and 'poor' from a given string, if 'not' follows the 'poor', replace the whole 'not'...'poor' substring with 'good'.
# Return the resulting string
s = "not follows the poor followes bad"
not_pos = s.find("not")
poor_pos = s.find("poor")

if not_pos<poor_pos:
    v = s[:not_pos] + "good" + s[poor_pos+4:]
print(v)
# explanition :- If "not" appears before "poor", it replaces the whole "not ... poor" part with "good".

# 7. Program to find Greatest Common Divisor of two numbers.
# For example, the GCD of 20 and 28 is 4 and GCD of 98 and 56 is 14.

a = int(input("Enter first number:- "))
b = int(input("Enter second number:- "))
gcd = 1
for i in range (1 , a+1):
    if a % i == 0 and b % i == 0:
        gcd = i
print("GCD is:- ", gcd)

# method 2
import math
n1 = int(input("Enter first num:- "))
n2 = int(input("Enter second num:- "))
print("The GCD of the number is :- ", math.gcd(n1,n2))

# 8. Write a Python program to check whether a list contains a sublist.
lst = [10,20,30,40,50]
sub_lst = [10,20]

for i in range(len(lst)):
    if lst[i:i+len(sub_lst)] == sub_lst:
        print("sub_list found")
        break
else:
    print("sublist not found")

# 9. Write a Python program to find the second smallest number in a list.
m = [10, 20, 5, 8, 30]
m.sort()
print("Second smallest number is:", m[1])

# 10. Write a Python program to get unique values from a list.
a = [10,20,20,10,30,40,50,30]
set_a = set(a)
print("unique values in list:- ", set_a)

# method 2
unique = []
for i in a:
    if i not in unique:
        unique.append(i)
print("unique values in list:- ", unique)

# 11. Write a Python program to unzip a list of tuples into individual lists.

a = [(1, 2), (3, 4), (5, 6)]
list1 = []
list2 = []

for i,j in a:
    list1.append(i)
    list2.append(j)

print ("list 1 :- ", list1)
print("list 2 :- ", list2)

# 12. Write a Python program to convert a list of tuples into a dictionary
a = [(1, "one"), (2, "two"), (3, "three")]
d = dict(a)
print("Dictionary is:", d)

# method 2 
d = {}
for i,j in a:
    d[i] = j
print("Dictionary is:", d)

# 13. Write a Python program to sort a dictionary (ascending /descending) by value.
# Ascending means arranging numbers from smallest to largest
# Descending means arranging numbers from largest to smallest

d = {"a": 50, "b": 20, "c": 40, "d": 10}
values = list(d.values())
values.sort()
print("Ascending:", values)

# reverse=True
# Used inside sort() or sorted().
# It sorts the data in descending order (big → small).

values.sort(reverse = True)
print("Descending:", values)

# 14. Write a Python program to find the highest 3 values in a dictionary.
d = {"a": 50, "b": 20, "c": 80, "d": 40, "e": 70}
values = list(d.values())
values.sort(reverse=True)
print("Highest 3 values are:", values[:3])

# 15. Given a number n, write a python program to make and print the list of Fibonacci series up to n.
# Fibonacci is a sequence of numbers where each number is the sum of the two previous numbers.
n = int(input("Enter a number:- "))
a = 0
b = 1
for i in range(n):
    print(a)
    a,b = b,a + b

# 16. Counting the frequencies in a list using a dictionary in Python.
# Input : [1, 1, 1, 5, 5, 3, 1, 3, 3, 1,4, 4, 4, 2, 2, 2, 2]
a = [1, 1, 1, 5, 5, 3, 1, 3, 3, 1, 4, 4, 4, 2, 2, 2, 2]
freq = {}

for i in a :
    freq[i] = a.count(i)
print(freq)

# 17. Write a python program using function to find the sum of odd series and even series
# Odd series: 12/ 1! + 32/ 3! + 52/ 5!+……n
# Even series: 22/ 2! + 42/ 4! + 62/ 6!+……n

#  question can't understands properly, it was to tricky question...

#  can't understand the question properly...

# 18. Python Program to Find Factorial of Number Using Recursion
def fact(n):
    if(n==0):
        return 1
    else:
        return n * fact(n-1)

print("The factorial of the number is ",fact(5))


# 19. Write a Python function that takes a list and returns a new list with unique elements of the first list.
def unique_list(a):
    return list(set(a))
list1 = [1, 2, 2, 3, 4, 3, 5]
print("Unique elements:", unique_list(list1))

# 20. Problem Statement : Password Generator
# Make a program to generate a strong password using the input given by the user. To generate a password, randomly take some words from the user input and then include numbers, special characters and capital letters to generate the password. Also, keep a check that password length is more than 8 characters.
# Note: Include Exception handling wherever required. Also, make a ‘User’ class and store the details like user id, name and password of each user as a tuple.

#  init =  it is a constructor method used to initialize object values when an object is created.
# topic not done yet in class...


# Q = 17 & 20 is querry question 


