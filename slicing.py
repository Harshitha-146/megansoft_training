# name="harshitha"
# fruits=["mango",'banana','apple','cherry','papays']
# num=(10,20,30,40,50,60,70,80,90,100)
# print("slicing a string:",name[0:6])
# print(name[0::4])
# print("slicing a list:",fruits[0::2])
# print(fruits[0:3])
# print("slicing a tuple:",num[1::3])
# print(num[0:8:2])
# print("reverse slicing",num[::-3])
#pritn("weekends",sales[::7])

sales = [
    100, 200, 150, 180, 220, 300, 350,
    120, 160, 190, 210, 230, 400, 450,
    130, 170, 200, 240, 250, 380, 420,
    140, 180, 210, 260, 270, 410, 460,
    150, 190
]

weekday_sales = (
    sales[0::7] +
    sales[1::7] +
    sales[2::7] +
    sales[3::7] +
    sales[4::7]
)

weekend_sales = sales[5::7] + sales[6::7]

print("Weekday sales:", weekday_sales)
print("Weekend sales:", weekend_sales)
