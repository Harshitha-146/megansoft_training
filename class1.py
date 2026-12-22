a=5   #int cannot have decimals
x=5.2 # float must have a decimal value

print("value of a=",a,"datatype of a is:",type(a))
print("\nvalue of x=",x,"datatype of x is:",type(x))

name='harshitha'
print("\nmy name is:",name,"",type(name))
#name[1]='j'
#print("srtings are immutable",name)

d=2+3j
print("\n",d,type(d))
# print(d > 5)# complex numbers cannot be compared directly

list=[3,5,6,3,2,2]
print("\nmy list is",list,"",type(list))
#print("list follows indexing:",list[10])

tuple=(1,4,2,21)
print("\n",tuple,type(tuple))
#tuple[1]=5
#print("tuples are immutable",tuple)

dict={'name':"harshitha",'batch':2026,'batch':"MCA"}
print("\nDictionarie's keys must be unique",dict)

set1={1,3,5,2}
print("\noriginal set is:",set1)
#print("sets doesn't suppot indexing",set1[3])

boolean=True
print("\nboolean can only have either true or false as its values:",type(boolean))





