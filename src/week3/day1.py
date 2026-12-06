# Files and pathlib

# 1.1 Create data/sample.log by hand with these 8 lines:

# 2026-11-12 10:00:01 INFO System start
# 2026-11-12 10:00:05 INFO Pump on
# 2026-11-12 10:02:13 WARN Pressure high valve_3 215
# 2026-11-12 10:02:40 ERROR Valve valve_3 stuck
# 2026-11-12 10:05:00 INFO Pressure normal valve_3 180
# 2026-11-12 10:07:22 ERROR Sensor s2 timeout
# 2026-11-12 10:09:10 WARN Oil temp high 92
# 2026-11-12 10:10:00 INFO System stop

# 1.2 Read the file line by line and print only the ERROR lines. Expected: 2 lines.

f = open("data\\sample.log","r") # this opens the file

#print(f.readline())

f.close() # it is good practice to close the file

# by default the open mode is read
with open("data\\sample.log") as my_file: # "with" will automatically close the file when its suit finishes.
    print(type(my_file))
    write_file =  open("data\\errors.log","w")
    for line in my_file: # at time we are iterating line by line
        if line.find("ERROR") != -1:                
            write_file.write(line) # 1.3 Write those error lines to data/errors.log. Use Path("data") / "errors.log" to build the path.
            print(line)

    write_file.close()    

# 1.4 List all .log files in data/ using Path.glob.
from pathlib import Path

p = Path('data')
#for files in p.iterdir():
    #print(files)
for log_files in p.glob("*.log"): # this will give you all files present in the directory
    print(log_files)