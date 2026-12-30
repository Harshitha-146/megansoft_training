
numbers = [10, 15, 20, 25, 30, 35]

# result = tuple(filter(lambda n: n % 2 == 0, numbers))

# print(result)
# numbers = [12, 17, 20, 25, 30, 33, 40, 45]
# d=list(filter(lambda x:x%5==0 and x%2==0,numbers))
# print(d)
# marks = [85, 32, 90, 45, 76, 28, 95, 60]
# fill=list(filter(lambda n:n>=60 and n<90,marks))
# print(fill)


# numb = [10, 15, 20, 25, 30, 35, 40]
# # to filter even numbers
# even=list(filter(lambda n:n%2==0,numb))
# # to return squares of filtered even numbers 
# squ=list(map(lambda s:s*s,even))
# print(squ)
# # can also be written in one line
# result = list(map(lambda n: n*n, filter(lambda n: n%2==0, numb)))
# print(result)

square=lambda n:n*n
print(square(5))
largest=lambda a,b:a if a>b else b
print(largest(4,1))
check=lambda num:"even" if num%2==0 else "odd"
print(check(5))
addition=lambda n1,n2,n3:n1+n2+n3
print(addition(4,6,8))