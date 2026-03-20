student_info={
    "id1":{"name":"Sara", "class":"12", "subject":"Physics,math, chemistry"}, 
    "id2":{"name":"John", "class":"12", "subject":"Physics,math, chemistry"},
    "id3":{"name":"Sara", "class":"12", "subject":"Physics,math, chemistry"},
    "id4":{"name":"Arjun", "class":"12","subject":"Physics,math, chemistry"}
}

result={}
seen_keys=[]

for id, info in student_info.items():
    unique=(info["name"], info["class"], info["subject"])

    if unique not in seen_keys:
        seen_keys.append(unique)
        result[id]=info

for a, b in result.items():
    print(a, ":",b)