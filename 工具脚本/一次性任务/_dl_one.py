
import sys, urllib.request
from PIL import Image
u, f = sys.argv[1], sys.argv[2]
req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 gallery'})
data=urllib.request.urlopen(req,timeout=25).read()
if len(data)<1500: raise ValueError('too small')
open('_gal_pics/'+f,'wb').write(data)
im=Image.open('_gal_pics/'+f); im.verify()
print('OK',f,Image.open('_gal_pics/'+f).size)
