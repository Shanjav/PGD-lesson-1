info={
    'name':'Shan',
    'age':'13',
    'school':'whalley range',
}

print(info.keys())
print(info.values())
print(info['school'])
print(info['age'])

hobby=input("What's your hobby?")
info['hobby']=hobby
print(info)