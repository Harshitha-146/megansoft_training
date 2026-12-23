matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
even_num=[m for row in matrix for m in row if m%2==0]
print(even_num)
# matrix = [[1, 2, 3],
#           [4, 5, 6],
#           [7, 8, 9]]
# line=[m for row in matrix for m in row]
# print(line)
# marks = [95, 75, 45, 88, 30]
# list=["A" if m>=90  else "B" if m>=70 else "C" if m>=50 else "fail"  for m in marks]
# print(list)
# ages = [12, 18, 25, 15, 30]
# check=["eligible"if a>18 else "not eligible" for a in ages]
# print(check)
# numbers = [10, 15, 20, 25, 30, 35, 40, 45]
# num=[n for n in numbers if n>15 and n<40 and n%2==0 ]
# print(num)
# numbers = [2, 5, 8, 10, 13, 15]
# squ=[n*n for n in numbers if n%2==0]
# print(squ)
# numbers = [10, 15, 20, 25, 30, 35, 40]
# greater_num=[n for n in numbers if n>20]
# print(greater_num)
scores = [92, 74, 58, 35]

# grades = ["A" if s >= 90 else "B" 
#           if s >= 70 else "C" 
#           if s >= 50 else "Fail" 
#           for s in scores]

# print(grades)
# grades=[]

# for s in scores:

#     if s >= 90:

#         grades.append("A")

#     elif s >= 70:

#         grades.append("B")
#     elif s >= 50:
#         grades.append("C")
#     else:
#         grades.append("Fail")
 

# age=[24,12,37,18]
# # eligible=[i for i in range(len(age)) if age[i]>18]

# print("eligible for vote",eligible)
# words = ["Python", "SQL", "python", "GenAI", "sql"]
# unique_lower = {w for w in words}
# print(unique_lower) 
matrix = [[1, 2, 3], [4, 5, 6]]
 
# flat = []
# for row in matrix:          # 1. Outer loop
#     for num in row:         # 2. Inner loop
#         flat.append(num)    # 3. Result
# flat=[num for row in matrix for num in row]
# print(flat)  # [1, 2, 3, 4, 5, 6]
