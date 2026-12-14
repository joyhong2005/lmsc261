skateboard_colors = {}
i = 0

while i < 4:
    name = input("put the name of skater " + str(i) + ": ")
    color = input("put the skateboard color: ")

    skateboard_colors[name] = color

    i = i + 1

print(skateboard_colors)