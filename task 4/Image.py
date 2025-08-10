from PIL import Image

image = Image.open(r"C:\Users\pc\Downloads\wallpaper\wallpaperflare.com_wallpaper.jpg")
width, height = image.size
image = image.convert("RGB")
pixels = image.load()

for x in range(width // 4):
    for y in range(height):
        pixels[x, y] = (0, 0, 0)

image.save("modified_image.jpg")
print("Image saved as 'modified_image.jpg'")