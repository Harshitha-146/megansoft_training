# # bank transaction
# try:
#     withdrawal=int(input("enter the amount"))
#     balance = 5000
#     if(withdrawal>balance):
#         print("Insufficient balance")
#     else:
#         balance-=withdrawal
# except ValueError:
#     print("print  a valid number")
# else:
#     print("balance:",balance)
# finally:
#     print("Thank you for using ATM")


# Student Marks Validation
# try:
#     marks=int(input("enter your marks:"))
#     if marks<0 or marks>100:
#         raise ValueError("invalid marks")
#     else:
#         print("valid marks",marks)
# except ValueError as e:
#     print(e)



# Employee Salary Validation
# try:
#     salary=int(input("enter your salary"))
#     if salary<0:
#         raise ValueError("salary cannot be negative")
#     elif salary==0:
#         raise ValueError("Salary cannot be zero")
#     else:
#         print("valid salary")
# except ValueError as e:
#     print(e)




# # Online Registration
# try:
#     user_name=input("enter user name:")
#     if user_name=="":
#         raise ValueError("Username cannot be empty")
#     elif len(user_name)<5:
#         raise ValueError("Username must contain at least 5 characters")
#     else:
#         print("Registration successful")
# except ValueError as e:
#     print(e)




# Password Validation
# try:
#     pwd=input("enter the password")
#     if pwd=="":
#         raise ValueError("Password cannot be empty")
#     elif len(pwd)<8:
#         raise ValueError("Password must contain at least 8 characters")
#     else:
#         print("Password accepted")
# except ValueError as e:
#     print(e)




# # File Handling Exception/
# try:
#     f_name=input("enter file name")
#     with open(f_name, "r") as file:
#         data = file.read()
#         print(data)

# except FileNotFoundError:
#     print("file not exist")





# Student Result System
class InvalidMarks(Exception):
    pass
try:
    marks=int(input("enter marks:"))
    if marks<0 or marks>100:
        raise InvalidMarks("enter valid marks")
    else:
        print("valid marks")
except InvalidMarks as e:
    print(e)

except ValueError:
    print("Please enter numbers only")

else:
    print("Result processing completed")

finally:
    print("Thank you")
