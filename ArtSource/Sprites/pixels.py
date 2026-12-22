"""Small pixel brushes for authoring original sprites at 1:1, no filtering."""
from pathlib import Path
from PIL import Image,ImageDraw

DEST=Path(__file__).resolve().parents[2]/'Assets/Resources/Sprites'
DEST.mkdir(parents=True,exist_ok=True)

def palette(names,colors):
    values=colors.split()
    assert len(names)==len(values),(names,values)
    return {k:tuple(bytes.fromhex(c))+(255,) for k,c in zip(names,values)}

def sprite(w,h,pal,rows="",x=0,y=0):
    im=Image.new("RGBA",(w,h))
    if rows: brush(im,pal,x,y,rows)
    return im

def brush(im,pal,x,y,rows):
    for j,row in enumerate(rows.strip().split()):
        for i,k in enumerate(row):
            if k!='.' and 0<=x+i<im.width and 0<=y+j<im.height:
                im.putpixel((x+i,y+j),pal[k])

def stroke(im,pal,key,xy,width=1):
    ImageDraw.Draw(im).line(xy,pal[key],width,joint="curve")
def shape(im,pal,key,xy):
    ImageDraw.Draw(im).polygon(xy,pal[key])

def sheet(name,frames,cols):
    w,h=frames[0].size
    im=Image.new('RGBA',(w*cols,h*((len(frames)+cols-1)//cols)))
    for i,fr in enumerate(frames):
        assert fr.size==(w,h)
        im.paste(fr,(i%cols*w,i//cols*h))
    im.save(DEST/(name+".png"))
    return im
