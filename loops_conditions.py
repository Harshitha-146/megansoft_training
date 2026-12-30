# #example 1
total = 0

choice = "yes"

while choice == "yes":
    price = int(input("Enter product price: "))
    total += price

    choice = input("Do you want to add another product? (yes/no): ")

print("Total shopping bill:", total)
print("Proceed to payment!")

#example 2
age=[24,12,37,18]
# for i in range(len(age)):
#     if(age[i]>18):
#         print(age[i],"eligible for vote")
#     else:
#         print(age[i],"not elegible")

# #example 3
students = [
    {"name": "Ravi", "marks": 85},
    {"name": "Priya", "marks": 90},
    {"name": "Arun", "marks": 35},
    {"name": "Kiran", "marks": 28},
    {"name": "Sneha", "marks": 95}
]

failed_students = []
passed_students = []

for details in students:

    if details["marks"] >= 40:
        passed_students.append(details["name"])
    else:
        failed_students.append(details["name"])

print("Passed students:", passed_students)
print("failes students",failed_students)

# #example 4
days=('monday','tuesday','wednesday',
      'thursday','friday','saturday','sunday')
have_class=[]
no_class=[]
for i in days:
    if (i=='saturday'or i=='sunday'):
        no_class.append(i)
    else:
        have_class.append(i)
print("there is a class on:",have_class)
print("there is no class on:",no_class)

# #example 5
# bill=int(input("enter your bill amount:"))
# if(bill>0):
#     if(bill>=5000 and bill<10000):
#         print("the bill gets the 5% of discount",bill-(bill*0.05) )
#     elif(bill>=10000 and bill<15000):
#         print("the bill gets the 10% of discount",bill-(bill*0.10) )
#     elif(bill>=15000):
#         print("the bill gets the 30% of discount",bill-(bill*0.30))
#     else:
#         print("the amount is not eligible for discout")
# else:
#     print("please enter a valid bill amount")

# # example 6
# correct_pin = 1234
# pin = 0

# while pin != correct_pin:
#     pin = int(input("Enter your PIN: "))

# print("PIN accepted. Welcome!")

    
