import json

def check_age_experience(skaters):
    for skater in skaters:
        name = skater["name"]
        age = skater["age"]
        is_experienced = skater["is_experienced"]

        if age >= 14 and is_experienced:
            print(f"Hi {name}, hiiii welcome to the skate park!!!!!")


try:
    file = open("skaters.json", "r")
    skaters = json.load(file)
    file.close()

    check_age_experience(skaters)

except FileNotFoundError:
    print("Error: skaters.json file not found.")