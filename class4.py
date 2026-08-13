#   list mutuable-changable 
fruit=["apple","banana","mango", 1,2,3, True, False]
fruit[1] = "orange" # replace
fruit.insert(2, "grapes") # insert
fruit.append("kiwi") # add at the end
fruit.remove("mango") # remove
print(fruit[1])

print(fruit)
print()
last = fruit.pop() # remove last element
print("after:")
# fruit=["grapes","banana","mango", "kiwi" ]
print(fruit.index("banana"))
print(fruit.index(2))
print(fruit.count("banana"))    
fruit.sort()  # sort
print("slice: ")
print(fruit[0:2]) # slice
print(fruit)
 

name=("Kanchan", "paswan", "kumar" , "pratistha", "Kanchan" "sharma") 
# tuple immutable-not changeable
# print(name.index("kumar"))
print(name.count("Kanchan"))



capitals ={
    "nepal": "kathmandu",
    "usa": "washington d.c.",
    "andhra pradesh": "hyderabad",
    "france": "paris",
    "uk": "london"}

print(capitals["nepal"])

print(capitals.get("uk"))

capitals["nepal"] = "ktm" # update
print(capitals)

capitals["japan"] = "tokyo" # update for single value
print(capitals)

capitals.update ({
    "china": "beijing",
    "spain": "madrid",
    "portugal": "lisbon"
    }) 
# update for multiple values
print(capitals)


print(capitals.keys()) # print keys
print(capitals.values()) # print values
print(capitals.items()) # print key and values

capitals_backup = capitals.copy() # copy
print(capitals_backup)


#  CONDITION 

is_raining = False
if is_raining:
    print("take an umbrella")
else:
    print("no need to take an umbrella")
password = input("Enter your password: ")
 
if password == "asmita":
    print("login successful")
else:
    print("login failed")

score = int(input("Enter your score: "))
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")   
else:
    print("Grade: D")

# traffic light
light=input("colour?").lower()
if light == "red":
    print("stop")   