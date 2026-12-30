# bank balance update
def bank_account(balance):
    def deposit(amount):
        nonlocal balance
        balance+=amount
        print(balance)
    return deposit
# balance is passed
result1=bank_account(1000) 
# depositing amount is passed
result1(50)

def counter():
    count=0
    def increment():
        nonlocal count
        count+=1
        print("updated count",count)
    return increment
updated=counter()
updated()
updated()
updated()


def shopping_cart():
    total=0
    def add_item(price):
        nonlocal total
        total+=price
        print("updated total amount",total)
    return add_item
final=shopping_cart()
final(500)
final(1900)
final(640)


def multiplier(n1):
    def inner(n2):
        return n1*n2
    return inner
double=multiplier(2)
triple=multiplier(3)
print(double(10))
print(triple(10))
