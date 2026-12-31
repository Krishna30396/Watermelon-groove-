# Lays a render on the page's pink to look at it: python view.py in.png out.jpg [size]
import sys; from PIL import Image
a = Image.open(sys.argv[1]).convert('RGBA'); b = Image.new('RGBA', a.size, '#E4698A'); b.alpha_composite(a); k = int(sys.argv[3]) / max(a.size) if len(sys.argv) > 3 else 1; b.convert('RGB').resize((round(a.width * k), round(a.height * k)), 3).save(sys.argv[2], quality=92)
