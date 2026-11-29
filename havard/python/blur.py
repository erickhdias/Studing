from PIL  import Image, ImageFilter

before = Image.open("bridge.jpg")
after = before.filter(ImageFilter.BoxBlur(3))
after.save("out.bmp")