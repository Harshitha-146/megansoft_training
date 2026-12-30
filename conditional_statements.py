# answer=str(input("how was the answer"))
# if answer=="complete":
#     print("appreciate her and move on to the next topic")
# elif answer=="partial":
#     print("give a quick hint / help her fill in the missing pieces")
# else:
#     print("pass the question to Harshitha and Dhanesh instead")
# final=int(input("was the answer complete yes/no:"))
# if final=="yes":
#     print("appreciate her/him and move on to the next topic")
# else:
#     print("tell Alekhya that the team needs to practice and understand the concepts well")
for i in range(1,11,2):
    print(i)
name="seetha"
num=5
# print(name+num)
user = {"name": "Alice", "role": "Intern", "skills": ["Python"]}
 
# 1. Safe lookup — NEVER crash on missing keys
print(user.get("city", "Not Provided"))   # "Not Provided" (no KeyError!)
 
# 2. Iterating cleanly
for key, value in user.items():
    print(f"{key} -> {value}")
 
# 3. Merging dicts (Python 3.9+)
defaults = {"active": True, "role": "Trainee"}
profile = defaults | user   # Right side ('user') wins on duplicate keys!