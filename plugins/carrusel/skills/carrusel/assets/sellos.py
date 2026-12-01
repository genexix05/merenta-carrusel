import sys
from PIL import Image, ImageDraw, ImageFont
font_path, out = sys.argv[1], sys.argv[2]
tones = {
  'go':   ('¡TE RENTA!',    '#DCF5E4', '#15803D'),
  'wait': ('ESPERA…',       '#FDEFC8', '#B45309'),
  'no':   ('¡NO TE RENTA!', '#FDE2E0', '#DC2626'),
}
W, H, R = 860, 230, 72
for key,(label,bg,fg) in tones.items():
    size = 150
    while True:
        f = ImageFont.truetype(font_path, size)
        bb = f.getbbox(label)
        if bb[2]-bb[0] <= W-110: break
        size -= 4
    im = Image.new('RGBA', (W, H), (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,W-1,H-1), radius=R, fill=bg)
    tw, th = bb[2]-bb[0], bb[3]-bb[1]
    d.text(((W-tw)/2-bb[0], (H-th)/2-bb[1]), label, font=f, fill=fg)
    pad = 40
    canvas = Image.new('RGBA', (W+2*pad, H+2*pad), (0,0,0,0))
    canvas.paste(im, (pad,pad))
    canvas = canvas.rotate(3, resample=Image.BICUBIC, expand=False)
    canvas = canvas.crop(canvas.getbbox())
    canvas.save(f'{out}/veredicto-{key}.png')
    print(key, size, canvas.size)
# wordmark
f = ImageFont.truetype(font_path, 120)
label='¿ME RENTA?'
bb=f.getbbox(label)
im=Image.new('RGBA',(bb[2]-bb[0]+20, bb[3]-bb[1]+20),(0,0,0,0))
ImageDraw.Draw(im).text((10-bb[0],10-bb[1]),label,font=f,fill='#FF6A13')
im.save(f'{out}/wordmark-merenta.png'); print('wordmark', im.size)
