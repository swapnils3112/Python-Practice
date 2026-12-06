# 4.1 Convert each parsed log line to a dict like
# {"date": ..., "time": ..., "level": ..., "message": ...}
# and save the list as data/sample.json, using indent=2.

import json

# dumps will create dictionary to string

my_list = []
write_file = open("data//sample.json","w")
with open("data//sample.log") as my_file:
    for mystr in my_file:
        my_dict = dict()
        split = mystr.split(maxsplit=3)
        my_dict["date"] = split[0]
        my_dict["time"] = split[1]
        my_dict["level"] = split[2]
        my_dict["message"] = split[3]
        my_list.append(my_dict)
        #json_string = json.dumps(my_dict,indent=2) # this will convert the string which is in json format
        #write_file.write(json_string)


with open("data//sample.json","w", encoding="utf-8") as json_file:
    json.dump(my_list, json_file, indent=2) # there two different API's dump and dumps 


# 4.2 Load the JSON file back and count the entries for each level.
# Expected:
# INFO: 4,
# WARN: 2,
# ERROR: 2.

with open("data//sample.json",encoding="utf-8") as json_file:
    data = json.load(json_file)

counts ={}

for d in data:
    #print(type(d))
    level = d["level"]
    if level not in counts:
        counts[level] = 0
    counts[level] +=1

print(counts)



# 4.3 Try json.dumps on a datetime object. It fails; find out why and fix it with default=str.

from datetime import datetime

now = datetime.now()

#json.dumps(now) # this will give you error 

now_time = json.dumps(now,default=str)

print(now_time)

