age=18
name="小明"

hobbies=["阅读","编程","听音乐"]

profile = {
    "name": name,
    "age": age,
    "hobbies": hobbies,
}

print(profile)

# print("爱好：")
# for hobby in hobbies:
#     print(hobby)


for hobby in profile["hobbies"]:
    print(hobby)


profile["age"]+=1
print("年龄：", profile["age"])

profile["name"] += " (学生)"
print("姓名：", profile["name"])

profile["hobbies"].append("运动")
print("爱好：", profile["hobbies"])

print("一年以后\n:",profile)


def show_profile(p):
    # print(show_profile)
    print(f"-------------姓名--------------：{p["name"]}")
    for hobby in p["hobbies"]:
        print(f"--- 随便{hobby}---123")



show_profile(profile)