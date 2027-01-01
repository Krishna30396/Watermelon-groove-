import sys; from PIL import Image
S=sys.argv[1]; z=int(sys.argv[3]); w=Image.new('RGB',(z*4,z))
for i,(n,b) in enumerate([('hurts','#A82C55'),('while','#3D0A1C'),('straight','#3B7A4A'),('checkup','#FCE8EC')]):
    a=Image.open(f'card-art/out/card-{n}{S}.png').convert('RGBA').resize((z,z),3); k=Image.new('RGBA',(z,z),b); k.alpha_composite(a); w.paste(k.convert('RGB'),(i*z,0))
w.save(sys.argv[2])
