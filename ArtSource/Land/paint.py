"""Hand-authored pixel layers. No scaling, AA, or color management in source."""
from PIL import Image,ImageDraw,ImageColor
from pathlib import Path
from math import sin,cos,pi,sqrt
from random import Random
import functools,sys

base=Path(__file__).resolve().parents[2]
dst=base/'Assets'/'Resources'/'Land'
work=base.parents[1]/'work'
rnd=Random(1701)
r=rnd.randint
pick=rnd.choice
@functools.lru_cache(None)
def c(s):
    if type(s)==str: return ImageColor.getrgb('#'+s)
    return s
def mix(a,b,t):
    a,b=c(a),c(b)
    t=min(1,max(0,t))
    return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def pal(s):return [c(a) for a in s.split()]
def gradient(stops,y):
    for (a,start),(b,end) in zip(stops,stops[1:]):
        if y<=b:return mix(start,end,(y-a)/(b-a))
    return c(stops[-1][1])
def use(img):
    global im,d
    im=img;d=ImageDraw.Draw(im);return im
def layer(w,h=270):
    return use(Image.new('RGBA',(w,h)))
def box(x,y,w,h,t):
    if w>0 and h>0:d.rectangle((x,y,x+w-1,y+h-1),c(t))
def spot(x,y,t):
    d.point((x,y),c(t))
def dot(x,y,a,b,t):
    d.ellipse((x-a,y-b,x+a,y+b),c(t))
def patch(t,*pts):
    d.polygon(pts,fill=c(t))
def draw(t,*pts):
    d.line(pts,fill=c(t))
def save(name):
    im.save(dst/f'{name}{world}.png',optimize=True)
def nimbus(x,y,lobes,col):
    # Stack lit scallops along the cloud's hand traced ridgeline.
    um,base,shade,rim,edge=col
    for ox,oy,a,b in lobes:
        u=x+ox;v=y+oy
        dot(u,v,a,b,shade)
        for k in range(13):
            ang=pi*(1+k/12)
            q=u+round(cos(ang)*a);m=v+round(sin(ang)*b)
            s=r(2,max(2,b//4))
            dot(q,m,s,max(2,s-1),rim)
            if k>4:
                dot(q+1,m+1,s,max(2,s-1),edge)
        dot(u-1,v-1,a,b,rim)
        dot(u-2,v-3,max(1,a-3),max(1,b-4),shade)
        for i in range(-a,a,3):
            s=int(sqrt(1-(i/a)**2)*b)
            spread=r(2,6)
            dot(u+i,v-s//3+r(0,3),spread,min(s//4+1,spread),shade)
        dot(u-2,v+b//3,a,b*2//3,base)
        for i in range(-a,a,4):
            s=int(sqrt(1-(i/a)**2)*b)
            spread=r(3,8)
            dot(u+i,v-s//7+r(0,4),spread,min(s//3+1,spread),base)
    for ox,oy,a,b in lobes:
        u=x+ox;v=y+oy
        for i in range(-a,a,4):
            s=int(sqrt(1-(i/a)**2)*b)
            m=v+s//3+r(-2,3)
            dot(u+i-3,m,r(4,8),r(2,max(2,s//3)),um)
            if r(0,2)==0:box(u+i,m+r(3,6),r(1,7),1,base)
    for i in range(-4,7):
        a,b=lobes[0][0]+r(-24,10),lobes[-1][0]+r(-16,21)
        box(x+a,y+i,b-a,1,um if i<2 else base)
    for _ in range(35):
        q=x+r(lobes[0][0]-30,lobes[-1][0]+30)
        box(q,y+r(7,11),r(2,21),1,pick((base,shade)))
def heavens():
    layer(480)
    for y in range(270):box(0,y,480,1,gradient(sky,y))
    nimbus(6,42,[(-4,-2,31,20),(35,-10,28,21),(62,-7,15,12),(85,-3,20,10),(103,1,12,5)],puff)
    nimbus(370,73,[(3,1,15,5),(21,-6,16,10),(38,-8,17,14),(66,-15,22,22),(82,-32,23,20),(103,-24,24,16),(130,-7,24,18)],puff)
    nimbus(154,88,[(0,1,14,7),(27,-2,20,12),(48,-7,12,12),(63,-2,14,7),(80,1,12,5)],[mix(p,sky[3][1],.18) for p in puff])
    for x,y,w in [(240,32,28),(272,39,12),(206,40,9),(89,73,30),(139,59,12),(325,21,21),(340,17,6),(298,104,35),(35,91,72),(437,112,68)]:
        for i in range(0,w,3):
            b=int(sin(i/w*pi)*w*.15)+1
            dot(x+i,y-r(0,b),r(1,7),b,puff[3])
            dot(x+i,y,r(2,10),b,puff[1])
        box(x-12,y+2,w+16,1,puff[2]);box(x+w-4,y+4,18,1,puff[3])
    save('sky')

def profile(points,sw=5):
    m=[]
    for (x,y),(u,v) in zip(points,points[1:]):
        for i in range(x,u):
            m.append(int(y+(v-y)*(i-x)/(u-x)+sin(i/6)*sw*.45+sin(i/2.5)*sw*.23+r(-sw,sw)*.15))
    return m
def peakline(points,a,b,k):
    outline=profile(points,7)
    for x,y in enumerate(outline):
        box(x,y,1,185-y,a)
        if outline[min(len(outline)-1,x+10)]>y+1:
            h=int(abs(sin(x/8)+sin(x/3))*5)
            draw(b,x,y,x-5,y+h+1)
            if x%4==0:draw(k,x,y,x-5,y+h+6)
    return outline
def fir(x,y,h,t,top=None):
    if h<3:return
    box(x,y-h,1,h,t)
    for i in range(h//6,h,2):
        j=round(i*.21+r(-1,1))
        draw(t,x-j,y-h+i+1,x,y-h+i-2,x+j,y-h+i+1)
        if top and j>=2 and i%3:draw(top,x+1,y-h+i-1,x+j,y-h+i)
def mills(x,y,walls,roof,base,light):
    patch(base,x-14,y,x-7,y-42,x+5,y-42,x+11,y)
    patch(walls,x-4,y,x-2,y-42,x+5,y-42,x+11,y)
    patch(roof,x-12,y-38,x-8,y-45,x,y-50,x+4,y-48,x+11,y-38)
    draw(light,x,y-50,x+4,y-48,x+11,y-38)
    box(x-11,y-38,22,2,roof)
    for i in [3,20]:box(x+1,y-i-9,3,7,base)
    box(x-15,y-15,30,2,roof)
    for a in range(-14,15,4):box(x+a,y-20,1,5,base)
    box(x-14,y-20,29,1,roof)
    for k in range(4):
        t=k*pi/2+.63
        def rot(i,j):return (x-2+round(i*cos(t)-j*sin(t)),y-37+round(i*sin(t)+j*cos(t)))
        patch(walls,*rot(5,1),*rot(27,1),*rot(27,5),*rot(5,5))
        draw(light,*rot(5,5),*rot(27,5),*rot(27,1))
        for i in range(5,28,4):draw(base,*rot(i,1),*rot(i,5))
        draw(mix('32233d',roof,.52),*rot(0,0),*rot(30,0))
    dot(x-2,y-37,3,3,'554057');dot(x-2,y-37,1,1,walls);spot(x-1,y-38,light)
def hamlet(x,y,p):
    a,b,d,e=p
    w=r(3,7);h=r(6,11)
    box(x-w,y-h,w*2,h,a);box(x,y-h,w,h,b)
    patch(d,x-w-1,y-h,x-w+3,y-h-5,x+w-3,y-h-5,x+w+1,y-h)
    draw(e,x-w+3,y-h-5,x+w-3,y-h-5,x+w+1,y-h)
    for j in range(2,h,4):
        for i in range(2,w,3):box(x+i,y-h+j,1,2,pick([a,e]))
def distant():
    layer(960)
    a,b,h,p,f,q,s=far
    peakline([(0,110),(50,58),(112,98),(164,80),(234,117),(278,92),(336,121),(403,101),(477,139),(533,122),(560,92),(586,107),(614,89),(647,99),(722,59),(779,87),(817,79),(900,133),(960,85)],a,b,h)
    yy=profile([(0,91),(138,122),(205,113),(274,140),(377,117),(425,135),(501,157),(553,136),(600,129),(705,105),(769,140),(860,105),(960,121)],4)
    for x,y in enumerate(yy):
        box(x,y,1,188-y,p)
        if r(0,1):fir(x,y+5,r(7,16),p)
    for j in range(9):
        x=413+j*17
        box(x,150,17,33,p)
        box(x+3,155,11,30,b)
        dot(x+8,158,5,5,b)
        box(x,150,17,1,h)
        for i in range(0,16,4):box(x+i,147,1,3,p)
        box(x,147,17,1,p)
    for x in [98,401,620,837]:
        for i in range(17):hamlet(x+r(-47,47),r(137,153),house)
        if x==401:mills(x,135,house[1],house[2],house[0],house[3])
        for i in range(8):hamlet(x+r(-47,47),r(147,154),house)
    yy=profile([(0,115),(69,145),(132,139),(187,132),(213,152),(300,161),(368,139),(411,147),(475,167),(518,169),(595,148),(628,137),(674,164),(769,144),(830,136),(930,152),(960,157)])
    for x,y in enumerate(yy):
        box(x,y,1,187-y,f)
        if r(0,2)==0:fir(x,y+5,r(7,17),f,p)
    for x in range(0,960,2):
        y=round(160+sin(x/20)*6+sin(x/55)*8+max(0,1-abs(x-482)/50)*15)
        box(x,y,2,186-y,q)
        if x<428 or x>543:
            fir(x,y+6,r(9,24),q,f)
        if r(0,3)==1:dot(x,y,6,6,q)
    for x in range(0,960,2):
        y=round(175+sin(x/17)*3+sin(x/45)*3)
        dot(x,y,r(3,8),r(2,7),s)
        box(x,y,2,185-y,s)
        box(x,y-r(1,4),r(1,6),1,pick([q,f]))
        if x%6==0:box(x,r(179,183),r(2,6),1,q)
    for x,y,w in [(457,69,3),(466,64,3),(477,65,2),(449,75,2),(282,84,2),(276,89,3),(265,90,2)]:
        draw(f,x-w,y-1,x-1,y,x,y+1,x+1,y-1,x+w,y-2)
    save('far')

