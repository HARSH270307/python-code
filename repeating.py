# my_list = [40,25,38,80,25,65,80,90,40]

# repeating = []
# non_repeating = []

# for item in set(my_list):
#     if my_list.count(item) > 1:
#         if item not in repeating:
#             repeating.append(item)
#     else:
#         non_repeating.append(item)

# print("\nRepeating values:")
# print(repeating)

# print("\nNon-repeating values:")
# print(non_repeating)

a = [40,25,38,80,25,65,80,90,40]

counts={}

for num in a:
    if num in counts:
        counts[num] +=1
    else:
        counts[num]=1
print(num)

print (counts)

b = {
    "repeating":[],
    "non repeating" : []}

for num,count in counts.items():
    if count >1:
      b["repeating"].append(num)
    else:
        b["non repeating"].append(num)
print("a=",a)
print(b)
