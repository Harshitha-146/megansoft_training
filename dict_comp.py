names=["ram","seeta","laxman","hanuman"]
d={n:"hi" for n in names}
print(d)
# numbers = [1, 2, 3, 4, 5]
# cubes={n:n*n*n for n in numbers}
# print(cubes)
numbers = [10, 15, 20, 25, 30, 35, 40]
even_squares={n:n*n for n in numbers if n%2==0}
print(even_squares)
names = ["Ravi", "Priya", "Arun", "Sneha"]
name_length={n: len(n) for n in names}
print(name_length)