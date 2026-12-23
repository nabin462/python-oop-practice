fruits={
    "name":"apple",
    "weight":4,
    "color":"red"
}
#print all keys
for key in fruits.keys():
    print(key)

#print all values
for value in fruits.values():
    print(value)

#print value and key
for value,key in fruits.items():
    print(key,value)

print(fruits.get("name"))