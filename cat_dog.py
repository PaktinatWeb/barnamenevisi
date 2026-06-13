from PIL import Image

path = input("آدرس عکس: ")

img = Image.open(path).convert("RGB")
img = img.resize((100, 100))

pixels = list(img.getdata())

r_total = 0
g_total = 0
b_total = 0

for r, g, b in pixels:
    r_total += r
    g_total += g
    b_total += b

n = len(pixels)

r_avg = r_total / n
g_avg = g_total / n
b_avg = b_total / n

print("R:", r_avg)
print("G:", g_avg)
print("B:", b_avg)

if r_avg > g_avg and r_avg > b_avg:
    print("رنگ غالب: قرمز 🔴")
elif g_avg > r_avg and g_avg > b_avg:
    print("رنگ غالب: سبز 🟢")
else:
    print("رنگ غالب: آبی 🔵")
