# students = ["Harshitha", "Ravi", "Priya", "Arun"]

# attendance = iter(students)

# print(next(attendance))
# print(next(attendance))
# print(next(attendance))
# print(next(attendance))
# numbers = [10, 20, 30, 40, 50]
# it=iter(numbers)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
names = ["Ravi", "Priya", "Arun", "Sneha"]
ite=iter(names)
print(next(ite))
print(next(ite))
#The for loop continues from where next() stopped.
for i in ite:
    print(i)
# num = [10, 20, 30, 40, 50]
# n=iter(num)
# print(next(n))
# print(next(n))
# print(next(n))
# for i in n:
#     print(i)
# students = ["Ravi", "Priya", "Arun", "Sneha"]
# st=iter(students)
# print(next(st))
# print(next(st))
# for i in st:
#     print(i)
# name = "Python"
# np=iter(name)
# print(next(np))
# print(next(np))
# print(next(np))
# for i in np:
#     print(i)
# student = {
#     "name": "Harshitha",
#     "age": 24,
#     "course": "Python"
# }
# d=iter(student)
# print(next(d))
# for i in d:
#     print(i)
# dv=iter(student.values())
# print(next(dv))
# for i in dv:
#     print(i)
# di=iter(student.items())
# print(next(di))
# for i in di:
#     print(i)/
# marks = (85, 90, 75, 95)
# mt=iter(marks)
# print(next(mt))
# print(next(mt))
# for i in mt:
#     print(i)
# def numbers():
#     for i in range(1,51):
#         if i%5==0:
#             yield i
a = [10, 20, 30]
b = ["A", "B", "C"]

for x, y in zip(a, b):
    print(x, y)
a = [1, 2, 3]

result = map(lambda x: x*x, a)

for i in result:
    print(i)
a = [10, 15, 20, 25, 30]

result = filter(lambda x: x > 20, a)

for i in result:
    print(i)
a = [10, 20, 30]

for i in reversed(a):
    print(i)
# r=numbers()
# for i in r:
#     print(i)
# def check(name):
#     for i in name:
#         if i.lower() in "aeiou":
#             yield i

# r=check("harshithA")
# print(next(r))
# for i in r:
#     print(i)
# words = ["apple", "banana", "orange", "grape", "umbrella", "mango"]
# def vowel(words):
#     for s in words:
#         if s[0].lower() in "aeiou":
#             yield s
# a=vowel(words)
# for i in a:
#     print(i)
# words1= ["Python", "Java", "SQL", "HTML"]
# def length(words1):
#     for s in words1:
#         yield len(s)
# r=length(words1)
# for i in r:
#     print(i)
numbers = [10, -5, 20, -8, 0, 15, -2]
def positive(numbers):
    for i in numbers:
        if i==0:
            print("0 is either +ve nor -ve")
        if i>0:
            yield i
r=positive(numbers)
for i in r:
    print(i)