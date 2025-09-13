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

for i in info.keys():
    print(i, ":", info[i])

if "marks" in info:
    print("it's here!")

else:
    print("it isn't here...")

info['food']='fried chicken'

print(info)

del(info["school"])

print(info)

info['food']='fries'

print(info)

info['marks']=[98, 48, 50, 37, 100]

print(info['marks'])

#index always started with 0

print(info['marks'][4])

# nested dictionary

classroom = {
'rema':{
    'age':'13',
    'hobby':'talking',
},
'chloe':{
    'age':'13',
    'hobby':'Drawing'
    
}

}

print(classroom.keys())
print(classroom.values())