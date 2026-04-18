#10.3
from PIL import Image, ImageDraw, ImageFont
holydays = {"Новый год": "1.jpg", "Др": "2.jpg", "1 сентября": "3.jpg", "Китайский новый год": "4.jpg", "8 марта": "5.jpg" }
ho=input("На какой праздник нужна открытка? ")
for_who=input("Кому открытка? ")
for_who+=', поздравляю!'
try:
    font = ImageFont.truetype("arial.ttf", 70)
except IOError:
    font = ImageFont.load_default()
if ho in holydays:
    image = Image.open(holydays[ho])
    imagedr = ImageDraw.Draw(image)
    imagedr.text((50, 100), for_who, font=font, fill=(0, 255, 255))
    image.show()
else:
    print("Такого праздника нет в списке")