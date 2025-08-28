# Bài 1:
# 1. Write python program:
# a) Convert two lists into a dictionary
a = ['a', 'b', 'c']
b = [1, 2, 3]
c = dict(zip(a, b))
print(c)
# b) Merge two Python dictionaries into one
a1 = {'a': 1, 'b': 2}
a2 = {'c': 3, 'd': 4}
b = {**a1, **a2}
print(b)
# c) Print the value of key ‘history’ from the below dict
c = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "math": 90,
                "history": 85
            }
        }
    }
}
print(c["class"]["student"]["marks"]["history"])
# d) Initialize dictionary with default values
d = ['John', 'Jane', 'Dave']
e = {"designation": 'developer', "salary": 8000}
f = dict.fromkeys(d, e)
print(f)
# e) Create a dictionary by extracting the keys from a given dictionary
z = {'a': 1, 'b': 2, 'c': 3}
k = ['a', 'c']
v = {k: z[k] for k in z}
print(v)
# f) Delete a list of keys from a dictionary
s = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
g = ['a', 'd']
for key in g:
    s.pop(key, None)
print(s)
# g) Check if a value exists in a dictionary
s = {'a': 1, 'b': 2, 'c': 3}
print(2 in s.values())
# h) Rename key of a dictionary
s = {'name': 'Alice', 'age': 25}
s['first_name'] = s.pop('name')
print(s)
# i) Get the key of a minimum value from the following dictionary
s = {'a': 100, 'b': 20, 'c': 300}
m = min(s, key=s.get)
print(m)
# j) Change value of a key in a nested dictionary
s = {'emp': {'name': 'John', 'salary': 8000}}
s['emp']['salary'] = 10000
print(s)
# 2. Write a Python program that counts the number of times characters appear in a text paragraph.
t = "Hello world. Welcome to Python!"
h = {}
for char in t:
    if char.isalpha():
        char = char.lower()
        h[char] = h.get(char, 0) + 1
print(h)
# 3. Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N.
def j(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return True
N = 20
p = [x for x in range(2, N) if j(x)]
r = {i+1: p[i] for i in range(len(p))}
print(r)

# Bài 2:
# Restructuring the company data: Suppose you have a dictionary that contains information about employees at a company. Each employee is identified by an ID number, and their information includes their name, department, and salary. You want to create a nested dictionary that groups employees by department so that you can easily see the names and salaries of all employees in each department. Write a Python program that when given a dictionary, employees, outputs a nested dictionary, dept_employees, which groups employees by department.
import json
employees = {
    1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
    1002: {"name": "Bob", "department": "Sales", "salary": 50000},
    1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
    1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
    1005: {"name": "Eve", "department": "Sales", "salary": 55000}
}
dept_employees = {}
for emp_id, emp_info in employees.items():
    dept = emp_info["department"]
    if dept not in dept_employees:
        dept_employees[dept] = {}
    dept_employees[dept][emp_id] = {"name": emp_info["name"], "salary": emp_info["salary"]}
print(json.dumps(dept_employees, indent = 2))

