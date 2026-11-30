import sys
from PIL import Image
out=sys.argv[1]; names=sys.argv[2:]
ims=[Image.open('shots/%s.png'%n).convert('RGB').resize((1024,576),Image.LANCZOS) for n in names]
W=1024; H=576*len(ims)+4*(len(ims)-1)
s=Image.new('RGB',(W,H),(255,0,255))
for i,im in enumerate(ims): s.paste(im,(0,i*580))
s.save('shots/_%s.png'%out)
