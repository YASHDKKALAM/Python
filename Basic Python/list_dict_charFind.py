names=["all","apple","banana","cat","mango","dog"]

result={}

for name in names:
    key=name[0].lower()

    if key is not result:
        result[key]=[]

    result[key].append(name)

print(result)