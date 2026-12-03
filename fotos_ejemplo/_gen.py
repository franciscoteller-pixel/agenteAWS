from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = r"c:\datos\cursos\AWS_IA\practica\fotos_ejemplo"
FONT = r"C:\Windows\Fonts\arialbd.ttf"


def matricula(texto, w):
    """Matricula espanola (formato 1234 ABC) de ancho w, con banda azul y E."""
    h = round(w * 110 / 520)
    s = 4  # supersampling
    im = Image.new("RGB", (w * s, h * s), (20, 20, 20))
    d = ImageDraw.Draw(im)
    r = h * s // 8
    d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), r, fill=(20, 20, 20))
    b = max(2, h // 14) * s
    d.rounded_rectangle((b, b, w * s - 1 - b, h * s - 1 - b), r - b // 2, fill=(250, 250, 248))
    band = round(w * 0.1) * s
    d.rounded_rectangle((b, b, band + b, h * s - 1 - b), r - b // 2, fill=(0, 51, 153))
    d.rectangle((band // 2 + b, b, band + b, h * s - 1 - b), fill=(0, 51, 153))
    f_e = ImageFont.truetype(FONT, int(h * 0.30 * s))
    d.text((band // 2 + b, int(h * s * 0.72)), "E", font=f_e, fill="white", anchor="mm")
    for i in range(12):  # circulo de estrellas
        import math
        a = 2 * math.pi * i / 12
        cx, cy, rr = band // 2 + b, int(h * s * 0.28), int(h * s * 0.11)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        d.ellipse((x - 2 * s, y - 2 * s, x + 2 * s, y + 2 * s), fill=(255, 204, 0))
    f = ImageFont.truetype(FONT, int(h * 0.74 * s))
    area_x0, area_x1 = band + b, w * s - b
    d.text(((area_x0 + area_x1) // 2, h * s // 2 + int(h * s * 0.03)), texto,
           font=f, fill=(15, 15, 15), anchor="mm")
    return im.resize((w, h), Image.LANCZOS)


# ---- Foto 1: concept car en un salon (sin matricula original) ----
im = Image.open(D + r"\base1.jpg").convert("RGB")
p = matricula("5937 JLP", 300)
# zona oscura del paragolpes trasero, tapando el rotulo ISABELLA CONCEPT
im.paste(p, (330, 690))
im.save(D + r"\imagen-1.jpg", quality=92)

# ---- Foto 2: Lincoln; recorte del trasero ampliado + matricula espanola ----
im = Image.open(D + r"\base2.jpg").convert("RGB")
crop = im.crop((0, 1050, 560, 1330)).resize((1680, 840), Image.LANCZOS)
d = ImageDraw.Draw(crop)
# tapa la matricula americana con tono de sombra y desenfoca los bordes
mask = Image.new("L", crop.size, 0)
ImageDraw.Draw(mask).rectangle((520, 455, 770, 640), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(8))
crop.paste(Image.new("RGB", crop.size, (95, 95, 100)), (0, 0), mask)
p = matricula("7305 LMB", 360)
crop.paste(p, (645 - 180, 547 - p.size[1] // 2))
crop.save(D + r"\imagen-2.jpg", quality=92)
print("ok")
