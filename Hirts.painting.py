import colorgram
rgb_colour=[]
colors = colorgram.extract('jpg.1.jpg', 38)
for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_color = (r , g ,b)
    rgb_colour.append(new_color)
print(rgb_colour)
