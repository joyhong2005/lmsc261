import json

# Opening the file w Json
file = open("ramps.json", "r")

# Converting json for data 
ramps = json.load(file)

# Info printing
for k, v in ramps.items():
    print(f"{k}s favorite ramp is {v}")

# file end 
file.close()