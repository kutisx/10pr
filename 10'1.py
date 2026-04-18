#10.1
from PIL import Image
image = Image.open('phos.jpg')
cropped = image.crop((10, 0, 809, 1200))
image.show()
cropped.show()
cropped.save('phos_choppeddamn.jpg')
print(f"Размер: {image.width} х {image.height}")
print('мой арт бтвв')