#10.2
from PIL import Image
holydays = {"Новый год": "1.jpg", "Др": "2.jpg", "1 сентября": "3.jpg", "Китайский новый год": "4.gif", "8 марта": "5.jpg" }
ho=input("На какой праздник нужна открытка? ")
if ho in holydays:
    image = Image.open(holydays[ho])
    image.show()
else:
    print("Такого праздника нет в списке")