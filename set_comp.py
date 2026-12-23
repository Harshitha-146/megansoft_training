numbers = [10, 20, 10, 30, 20, 40, 50, 30]
unique={i for i in numbers}
print(unique)
number = [10, 15, 20, 25, 30, 35, 40, 45]
con={n for n in number if n%5==0 and n>20}
print(con)
a = [10, 20, 30]
b = a.copy()

b[1] = 100

print(a)

# lambda func with map
def square(n):
    return n * n

numbers = [2, 3, 4, 5]
# fun is applied to every value present in the numbers
# syntax:map(func,iterable)
result = map(square, numbers)

print(list(result))
