# Mark Zuckerberg ASCII Portrait
# Made only with loops, # and *

width = 60
height = 40

for y in range(height):
    line = ""
    for x in range(width):

        # Head
        if ((x-30)**2 + (y-18)**2) < 220:
            char = "#"
        else:
            char = " "

        # Hair
        if y < 12 and 18 < x < 42:
            char = "*"

        # Eyes
        if (10 < y < 13 and 22 < x < 25) or (10 < y < 13 and 35 < x < 38):
            char = "*"

        # Nose
        if 14 < y < 20 and x == 30:
            char = "*"

        # Mouth
        if y == 23 and 25 < x < 35:
            char = "*"

        # Shirt
        if y > 30 and 20 < x < 40:
            char = "#"

        line += char
    print(line)
