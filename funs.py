def register_skill(skill):
    user_skills=[]
    user_skills.append(skill)
    print(user_skills)
    return user_skills
print("Alice:", register_skill("Python"))
# User 2 logs in (new user, no skills passed)
print("Bob:", register_skill("GenAI"))
print("Bhavani:", register_skill("java"))

def register_skill(skill,user_skills=[]):
    user_skills.append(skill)
    print(user_skills)
    return user_skills
print("Alice:", register_skill("Python",[]))
# User 2 logs in (new user, no skills passed)
print("Bob:", register_skill("GenAI",[]))

print("Bhavani:", register_skill("java",[]))


