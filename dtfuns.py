num=-10
print("number",abs(num))
print("round off:",round(2.4456,2))

num1=2.345
print(num1.conjugate())

#working with lists
age=[1,4,7,3,76]
print("length of list is:",len(age))
age.append(4)#adds one element  at a time
print(age)
age.extend([5,2])
print(age)
print("\nlargest value in the list is:",max(age))
print("\nsmallest value in the list is:",min(age))
print("\nsum of values in the list:",sum(age))
print("\nsorted list is:",sorted(age))

#working on string
name="harshitha"
print(name)
full_name="Chinnappareddy Gari "+name
print(full_name)
print(name.islower())
print(name.endswith('a'))
print(name.index('i'))
print(len(name))
print("counting the occurace",full_name.count('a'))

#working with tuple
t=(20,40,30,50,20,20)
print("index of 20:",t.index(20))
print(t.count(20))

#working with dictionaries
student = {"name": "harshitha", "batch": 2026, "marks": [85,80,88]}
print("entries:",student.items())
print("keys:",student.keys())
print("name:",student.get('name'))
print("marks",student.pop("marks"))
print(student.clear())

# working with sets
set1={1,4,3,6,7}
set2={5,66,40,45,3,4}
print("common elements are:",set1.intersection(set2))
print("elements in both sets are:",set1.union(set2))
print("elements in only set1:",set1.difference(set2))
print(set1.pop())
set1.remove(7)
print(set1)