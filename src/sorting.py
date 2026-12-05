from operator import itemgetter, attrgetter

""" This script is attempt to expore the python sorting mechanism """

""" Sorting Using dicts
emp_sal = [{"Dept_Id": 2, "Emp_Id": 8, "Sal": 90000}
            ,{"Dept_Id": 1, "Emp_Id": 2, "Sal": 10000}
            ,{"Dept_Id": 1, "Emp_Id": 6, "Sal": 90000}
            ,{"Dept_Id": 1, "Emp_Id": 1, "Sal": 90000}
            ,{"Dept_Id": 2, "Emp_Id": 7, "Sal": 45000}
            ,{"Dept_Id": 1, "Emp_Id": 9, "Sal": 190000}
]
# Sort by Dept followed by Salary in descending order using lambda
#emp_sal_sorted = sorted(emp_sal, key = lambda d: (d["Dept_Id"], -d["Sal"]))

# Sort by Dept followed by Salary in descending order using the itemgetter
emp_sal_sorted = sorted(emp_sal, key = itemgetter("Dept_Id","Sal"), reverse = True)

print("Original List....")
for element in emp_sal:
    print(element)

print("\n")
print("Sorted List....") 
for element in emp_sal_sorted:
    print(element)   
"""

""" Sorting with using special values (NaN) 
from math import isnan
from itertools import filterfalse

data = [3.3, float('nan'), 1.1, 2.2]
print("Original List...")
for element in data:
    print(f"  {element}")

print("\n")
print("Sorting with the Nan...")
print(sorted(data, key = lambda x: 0 if isnan(x) else x))
"""

""" Sorting Using dicts - part 2
#data = [{'a': 1}, {'b': 200}, {'c': 200}]
data = [{'a': 1, 'b': 6}, {'d': 6}, {'c': 6}]
print(sorted(data, key=lambda d: (max(d.values()), min(d))))
"""

""" Sorting using Sets 
data = [{"z", "O", "a"}, {"B", "T", "M"}]
print(sorted(map(sorted, data)))
"""

""" Sorting using external sources/objects """
students = ['dave', 'john', 'jane'] 
newgrades = {'john': 'F', 'jane':'A', 'dave': 'C'}
print(sorted(students, key=newgrades.__getitem__, reverse = True))







    

