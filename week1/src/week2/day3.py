#dictionaries


# **********************3.1 *********************

#Build  error_codes = {"E101": "Low pressure", "E202": "Overheat", "E303": "Sensor fault"} . 
#Print each entry as E101 -> Low pressure using .items()

# error_codes = {"E101": "Low pressure", "E202": "Overheat", "E303": "Sensor fault"}

# print(error_codes.items())

# for data in error_codes.items():
#     #print(type(data)) # --->>> it returns the tuple 
#     print(f"{data[0]} -> {data[1]}")

## ************** 3.2 **********************
# Write lookup(code) , which returns the description, or "Unknown code" when the code isn't in the dict. '
# 'Don't use try 

# error_codes = {"E101": "Low pressure", "E202": "Overheat", "E303": "Sensor fault"}

# def lookup(value:str):
#     if error_codes.get(value) != None:
#         print(error_codes[value])
#     else:
#         print("Unknown code")

# lookup("E303")
# lookup("200")

# ## list(d) --> return the list of keys

# #print(list(error_codes)) --> print only keys



# for l in list(error_codes):
#     print(f"{l}, -> {list(error_codes).count(l)}") 

# ## sorted (d) --> this will sort the dictionay based on keys

# d = {x : x**2 for x in range(10)} # this is comprehension of dictionary

# print(d)

####################### 3.3 ***************************
# Count how many times each code appears in ["E101", "E202", "E101", "E303", "E101"] using a plain dict.
#  Then do it again with collections.Counter .{'E101': 3, 'E202': 1,'E303': 1}

# codes = ["E101", "E202", "E101", "E303", "E101"]

# code_dic ={}

# for code in codes:
#     if code in code_dic:
#         code_dic[code] = code_dic[code] + 1
#     else:
#         code_dic[code] =  1 

# print(code_dic)
# ### another way to print get the same is 
# from collections import Counter

# counts = Counter(codes)

# print(type(counts))

# print(counts)

######## 3.4 **************************
#Group the readings 
# [("v1", 120), ("v2", 90), ("v1", 130), ("v2", 95)] into
#  {"v1": [120,130], "v2": [90, 95]} . Hint: collections.defaultdict(list)



from collections import defaultdict

d1 = [("v1", 120), ("v2", 90), ("v1", 130), ("v2", 95)]

my_dict = {}

for key,value in d1:
    if key not in my_dict:
        my_dict[key]=[]
    my_dict[key].append(value)

print(my_dict)


#similaraly we can do this using default dict

grouped = defaultdict (list)

for key,value in d1:
    #grouped[key] =  value
    grouped[key].append(value)

#print(dict(grouped))

