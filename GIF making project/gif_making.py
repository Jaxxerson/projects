import imageio.v3 as gif

filenames=['chicklet1.png', 'chicklet2.png','chicklet3.png','chicklet4.png']
images=[]

for filename in filenames:
    images.append(gif.imread(filename))

gif.imwrite('chicklet.gif',images,duration = 500, loop = 0)
