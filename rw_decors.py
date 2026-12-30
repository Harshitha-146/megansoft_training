# # login verification
# def decor(fun):
#     def wrap(*args):
#         print("verifing login....")
#         fun(*args)
#         print("login complete")
#     return wrap
# @decor
# def login(username):
#     print("Welcome", username)
# login("Harshitha")

# # Shopping bill
# def de(func):
#     def wrap(*args,**kwargs):
#         print("Generating bill...")
#         func(*args,**kwargs)
#         print("Bill generated successfully!")
#     return wrap
# @de
# def bill(item, price):
#     print("Item:", item)
#     print("Price:", price)
# bill("laptop",60000)

# # Student marks
# def deco(func):
#     def wrap(*args,**kwargs):
#         print("checking marks ..")
#         func(*args,**kwargs)
#         print("marks checked")
#     return wrap
# @deco
# def marks(name, score):
#     print("Student:", name)
#     print("Marks:", score)
# marks("harshitha",95)

# # banking
# def bank(func):
#     def wrap(*args,**kwargs):
#         print("verifing account.....")
#         func(*args,**kwargs)
#         print("transaction complete")
#     return wrap
# @bank
# def withdraw(name, amount):
#     print(name, "withdrew", amount)
# withdraw("harshitha",5000)

# Employee salary
# def emp(func):
#     def wrap(name,*args,**kwargs):
#         print("calculating employee salary...")
#         sal=func(name,*args,**kwargs)
#         print("calculation complete")
#         return sal
#     return wrap
# @emp

# def salary(name, basic, bonus):
#     print("Employee:", name)
#     return basic + bonus

# total = salary("Harshitha", 10000, 25000)
# print("Salary:", total)


# Discount decorator
def discount(percent):
    def de(fun):
        def wrap(*args):
            
            result=fun(*args)
            total=(result*percent)/100
            final=result-total
            print("original price:",result)
            print("discount:",percent)
            return final
        return wrap
    return de
@discount(10)
def product(price):
    return price

print("final price:",product(50000))