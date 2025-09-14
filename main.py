from PIL import Image

image = Image.open('image.jpg')
image = image.convert('RGB')

width, height = image.size
pixels_data = {}

for y in range(height):
    for x in range(width):
        color = image.getpixel((x,y))
        pixels_data[(x, y)] = color

print(pixels_data)