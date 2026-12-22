wood=pal("31233b 503343 815040 b86a44 e59656 f7c588")
iron=pal("24243c 463551 715565 bb8a75")
fire=pal("c85047 ff8b34 ffd269 fff6b5")
leaves=pal("1d3240 204741 2f6250 518451 96ae58 d2ca6f")
awning=pal("632e44 a63b40 d8503d f68047 ffb954")
teal=pal("243249 21485a 206265 2b8181 69b19b")
willow_wood=(wood,leaves,awning,teal)

def branch(x,y,sz):
    a,b,d,e,h,g=leaves
    for i in range(-sz,sz,3):
        q=y-round(sqrt(abs(sz*sz-i*i))*.4)
        l=r(14,32)
        if abs(i)%9<3:l+=r(8,29)
        col=pick([b,d,d,d,e])
        for k in range(l):
            u=x+i+int(k*k*.003)
            v=q+k
            if r(1,10)>1:
                draw(col,u-1,v,u+1,v+2)
                if k%4==0:spot(u+1,v,pick([h,g]))
        if r(1,6)==1:
            spot(u,v+5,h);spot(u,v+6,e)
    dot(x,y,sz,sz*.5,b)
    for i in range(-sz,sz,4):
        q=int(sqrt(abs(sz*sz-i*i))*.56)
        v=y-r(-1,4)-q
        u=x+i
        for j,s in enumerate([a,b,d,e]):
            z=v+(3-j)*4
            dot(u,z,r(4,8),r(4,7),s)
            for _ in range(6):
                w=u+r(-5,5); f=z+r(-4,3)
                box(w,f,r(2,5),r(2,4),s)
        for _ in range(9):
            w=u+r(-7,8); f=v+r(-6,4)
            box(w,f,r(2,4),r(1,3),pick([h,h,e]))
            spot(w+2,f-1,pick([h,g,e]))
def tree(x,y):
    a,b,h,d,q,e=wood
    patch(a,x-27,y,x-13,y-12,x-8,y-57,x-19,y-80,x-47,y-98,x-47,y-102,x-14,y-87,x-20,y-125,x+3,y-125,x+6,y-87,x+25,y-98,x+55,y-119,x+77,y-120,x+48,y-104,x+25,y-85,x+8,y-70,x+5,y-50,x+14,y-8,x+29,y)
    patch(b,x-11,y,x-4,y-56,x-10,y-99,x-6,y-123,x-1,y-83,x+16,y-90,x+2,y-65,x+6,y-37,x,y-50,x+5,y)
    draw(h,x+15,y-4,x+8,y-15,x+2,y-43,x+5,y-73,x+27,y-93,x+48,y-104)
    for dx,dy,z in [(-23,-53,18),(36,-79,19),(-67,-79,26),(73,-103,24),(-16,-104,29),(-50,-127,34),(31,-124,32),(2,-140,34),(60,-150,22)]:
        branch(x+dx+r(-11,11),y+dy+r(-10,6),z+r(-5,5))
def grass(x,y,h):
    a,b,d,e,u,g=leaves
    for _ in range(11):
        n=x+r(-5,5);p=y-r(0,h);v=r(-3,4)
        draw(pick([a,b,d,e]),n,y,n+v,p)
        if r(0,3)==0:box(n+v,p,2,1,pick([u,g,'ede398','f6b16b','f08a70']))
def plank(x,y,w,h):
    a,b,u,m,t,l=wood
    box(x,y,w,h,a);box(x+1,y+1,w-2,h-2,u)
    box(x,y,w,1,t);box(x+2,y+1,w-4,1,m)
    for i in range(w//5):
        box(x+r(1,w-3),y+r(2,h-2),r(1,min(4,w//2)),1,pick([b,m,u]))
    spot(x+2,y+2,a);spot(x+w-3,y+2,a)
def column(x,y,w,h):
    a,b,u,m,t,l=wood
    box(x,y,w,h,a);box(x+1,y,w-2,h-1,u)
    box(x+1,y,1,h-1,b);box(x+w-2,y,1,h-1,t)
    for i in range(h//6):
        box(x+r(1,w-2),y+r(1,h-4),1,r(1,4),pick([b,m,u]))
    box(x,y,w,1,m);box(x+2,y,w-3,1,l)
def rope(x,y,w,h,t,sag=5):
    for i in range(w):
        v=y+round((h*i/w)+sin(i/w*pi)*sag)
        box(x+i,v,1,2,t)
        if i%3:spot(x+i,v,wood[4])
def light(x,y,w,h):
    ld.rectangle((x,y,x+w-1,y+h-1),c(fire[3]))
    glows.append((x+w//2,y+h//2,w+h))
def lantern(x,y):
    a,b,u,m,t,l=wood
    dot(x,y,4,6,a);box(x-4,y-4,9,9,fire[0])
    box(x-3,y-3,7,7,fire[1]);box(x-1,y-3,4,6,fire[2])
    box(x-3,y-6,7,2,b);box(x,y-6,3,1,t)
    box(x-3,y+5,7,1,m);box(x,y+6,1,3,fire[0])
    light(x-2,y-3,5,7)
def lanternpost(x,y):
    a,b,u,m,t,l=wood
    if world in [3,5,7,8,9]:
        pillar(x,y)
        return
    column(x-2,y-44,5,47);plank(x-6,y-43,23,4)
    for j in range(4):box(x-3,y-11+j*2,7,1,pick([t,u,m]))
    draw(m,x+2,y-33,x+8,y-39)
    draw(a,x+12,y-39,x+12,y-31)
    lantern(x+12,y-30)
def drum(x,y):
    a,b,u,m,t,l=wood
    dot(x,y-8,8,9,a);box(x-7,y-15,15,14,b)
    for i in range(-5,7,3):
        box(x+i,y-15,2,15,u if i<2 else m)
    box(x-7,y-16,15,2,m);box(x-6,y-16,13,1,t)
    for v in [-12,-4]:
        box(x-8,y+v,17,2,iron[0]);box(x+1,y+v,6,1,iron[2]);spot(x+5,y+v,iron[3])
def fishsign(x,y,p):
    a,b,u,m,t,l=wood
    draw(a,x-5,y-10,x-5,y+3);draw(a,x+5,y-10,x+5,y+3)
    box(x-11,y-6,23,13,a)
    box(x-10,y-5,21,11,b);box(x-9,y-4,19,9,u)
    box(x-8,y-4,17,1,m)
    if p==0:
        dot(x+1,y,5,2,l);patch(l,x-3,y,x-7,y-3,x-7,y+3)
        spot(x+4,y,a);box(x,y+2,2,2,t)
    if p==1:
        draw(l,x-6,y+1,x-4,y-2,x-2,y-2,x,y+2,x+2,y+2,x+5,y-2)
        draw(t,x-6,y+2,x-4,y-1,x-2,y-1,x,y+3,x+2,y+3,x+5,y-1)
    if p==2:
        draw(l,x-1,y-4,x-1,y+2,x+1,y+3,x+3,y+2,x+3,y)
        draw(t,x-2,y-4,x-2,y+2,x+1,y+4,x+4,y+2,x+4,y)
        box(x-3,y-3,4,2,l)
    if p==3:
        patch(l,x,y-4,x-4,y,x,y+4,x+4,y)
        patch(teal[3],x,y-2,x-2,y,x,y+2,x+2,y)
    if p==4:
        draw(l,x-5,y+3,x+1,y-3,x+5,y-3,x+6,y,x+1,y+3,x-3,y+3)
        box(x+2,y-1,2,2,l)
def vendor(x,y,coat):
    a,b,u,m,t,l=wood
    dot(x,y-4,8,8,a);box(x-6,y-10,13,10,coat[2]);box(x+3,y-10,2,10,coat[4])
    box(x-3,y-10,6,10,l);box(x-7,y-10,14,2,awning[3])
    dot(x,y-15,7,7,a);box(x-5,y-17,11,6,t);box(x-3,y-17,9,4,l)
    for j in [-1,4]:box(x+j,y-16,1,2,a)
    box(x+2,y-12,2,1,b);box(x-5,y-14,3,1,'cd6551')
    box(x-6,y-21,13,3,coat[2]);box(x-4,y-23,9,2,coat[3]);box(x-8,y-19,17,2,coat[4])
    box(x-4,y-18,11,1,coat[2]);box(x+1,y-19,4,1,l)
    for i in [-6,6]:box(x+i,y-2,3,3,l)
def counter(x,y,w,p):
    a,b,u,m,t,l=wood
    for j in range(-w,w,5):column(x+j,y-16,5,16)
    plank(x-w-2,y-17,w*2+4,5);plank(x-w,y-5,w*2,4)
    vendor(x+6,y-17,teal if p!=1 else awning)
    for i in range(-w+4,-4,4):
        dot(x+i,y-18,3,r(3,5),pick([leaves[4],fire[1],teal[4],awning[3]]));spot(x+i+1,y-20,l)
    box(x-w+1,y-19,w-4,3,u);box(x-w+1,y-19,w-4,1,t)
    fishsign(x+8,y-9,p)
def tiles(x,y,w,pal):
    a,b,m,t,l=pal
    for j in range(6):
        k=y+j*4
        for i in range(x-w-j*2,x+w+j*2,7):
            box(i,k,7,5,a);box(i+1,k,6,4,pick([b,b,m,m,t]))
            box(i+1,k,6,1,t);box(i+5,k,1,3,t)
            if r(0,1):box(i+3,k+1,2,1,l)
    plank(x-w-13,y+25,w*2+27,5);plank(x-w-2,y-2,w*2+5,4)
def shed(x,y,p):
    a,b,u,m,t,l=wood
    box(x-27,y-57,56,57,b)
    for i in range(-27,27,6):column(x+i,y-55,6,53)
    box(x-25,y-51,50,45,b)
    box(x-24,y-47,48,29,a)
    for j in [-19,11]:
        for i in range(2):
            box(x+j+i*6,y-40,5,14,fire[0]);box(x+j+i*6,y-39,4,12,fire[2]);light(x+j+i*6,y-38,4,10)
        plank(x+j-1,y-34,14,4)
    column(x-28,y-58,6,58);column(x+23,y-58,6,58)
    if world<5:
        column(x+10,y-88,9,28)
        for i in range(3):plank(x+9,y-89+i*4,11,4)
    if world==0:tiles(x,y-78,24,teal if p==0 else awning)
    else:shoproof(x,y-78,24,teal if p==0 else awning)
    draw(b,x-33,y-49,x-33,y-37)
    lantern(x-33,y-35)
    draw(a,x+32,y-49,x+32,y-36)
    lantern(x+32,y-34)
    for i in range(7):
        col=awning if i%2==0 else wood
        k=x-21+i*6
        box(k,y-48,6,6,col[3]);patch(col[4],k,y-43,k+5,y-43,k+2,y-38)
    counter(x,y,24,p)
def stall(x,y,p):
    a,b,u,m,t,l=wood
    box(x-18,y-45,37,43,b)
    for i in [-21,18]:column(x+i,y-49,5,49)
    for i in [-36,-27]:plank(x-19,y+i,39,5)
    for i in range(7):
        k=x-23+i*7
        col=awning if i%2==0 else wood
        patch(col[4] if i%2==0 else l,k,y-56,k+7,y-56,k+7,y-43,k,y-43)
        box(k,y-45,7,6,col[3] if i%2==0 else t)
        dot(k+3,y-40,3,3,col[3] if i%2==0 else t)
        box(k,y-44,7,1,col[2] if i%2==0 else m)
    plank(x-23,y-59,48,5)
    box(x-23,y-54,48,3,u)
    if world:marketroof(x,y-58,23,awning)
    lantern(x-19,y-31)
    counter(x,y,19,p)
def deck():
    a,b,u,m,t,l=wood
    for x in range(750,966,39):
        column(x-3,151,7,40)
        patch(a,x-14,171,x+14,171,x,186)
        draw(u,x-14,171,x-3,182)
        for j in range(3):box(x-4,155+j*2,9,1,pick([t,m,l]))
        if x<945:rope(x+3,156,33,1,b,5)
    for x in range(746,966,13):
        plank(x,164,13,8)
        box(x,164,12,1,l)
        box(x+1,166,10,1,t)
    for x in range(749,964,24):
        plank(x,170,24,5)
    box(967,164,5,11,a)
    box(965,170,6,5,a)
    box(968,165,3,7,u)
    box(967,164,5,1,l)
    box(965,170,6,1,t)
    box(966,171,4,2,b)
    spot(969,167,l)
    for x in range(759,968,39):
        column(x-3,165,7,23)
        for j in range(3):box(x-4,168+j*2,9,1,pick([t,m,b]))
    lanternpost(810,164)
    drum(792,164)
    lanternpost(939,164)
    drum(905,164)
    # Bucket and spare floats.
    box(913,155,9,10,a);box(914,156,7,8,teal[2]);box(914,156,7,2,teal[4])
    draw(l,912,158,915,160,919,160,922,158)
    box(901,145,13,3,b);draw(t,903,146,909,143,913,144)
def coast():
    global ld,glows
    a,b,u,m,t,l=wood
    night=layer(1200)
    ld=ImageDraw.Draw(night);glows=[]
    day=layer(1200)
    box(0,151,745,34,leaves[0])
    for i in range(0,740,5):
        dot(i,157,r(5,13),r(4,14),pick(leaves[:3]))
        grass(i,161,r(5,17))
    if world:woodland()
    else:tree(15,159);tree(204,157);tree(414,168);tree(554,161)
    box(0,162,746,25,b);box(0,166,745,5,m)
    for i in range(0,743,21):
        dot(i,177,16,7,b);dot(i,177,14,5,u)
        box(i-11,173,16,1,m);box(i-6,174,10,1,m)
    for i in range(0,744,2):
        dot(i,163,r(3,6),r(1,6),pick(leaves[2:5]))
        if r(0,2)==0:grass(i,167,r(3,9))
        box(i,r(168,171),r(1,5),1,pick([u,m,t]))
    for x in [57,88,225,249,316,441,523,648,662,685,724]:
        for j in range(5):grass(x+r(-12,10),169,r(4,14))
    station(140,165)
    shrine(270,165,False)
    if world!=0:shrine(380,165,True)
    else:
        plank(347,152,45,5)
        column(350,157,6,9);column(383,157,6,9)
        drum(330,165)
        lanternpost(331,165)
    shed(493,165,2)
    for i in [0,5,9]:
        draw(b,459+i,164,453+i,126-i,456+i,120-i)
        draw(t,460+i,164,454+i,126-i,457+i,120-i)
        box(456+i,146,4,14,m)
        dot(457+i,146,2,2,iron[0]);spot(458+i,146,l)
    drum(457,165)
    stall(608,165,1)
    shed(708,165,0)
    drum(654,165)
    drum(52,165);drum(88,165)
    for i in range(-20,22,10):column(i,125+i+3,10,57)
    plank(-19,147,51,6)
    for i in [19,28,30,40]:grass(i,167,10)
    rope(632,111,45,5,b,11)
    for j in range(4):
        dx=9+j*9
        y=114+round(5*dx/45+sin(dx/45*pi)*11)
        patch([l,teal[4],awning[3],l][j],629+dx,y-3,636+dx,y-3,633+dx,y+4)
    deck()
    if world:season()
    for x in range(12,752,21):
        if r(0,1):grass(x,177,r(6,9))
    save('near')
    use(night)
    for x,y,z in glows:
        rad=min(27,z*2)
        for u in range(x-rad,x+rad):
            for v in range(y-rad,y+rad):
                f=1-(((u-x)**2+(v-y)**2)**.5/rad)
                if f<=0:continue
                old=im.getpixel((u,v))
                spot(u,v,old if old[3]>160*f*f else (255,148,55,int(160*f*f)))
    save('lit')

def station(x,y):
    a,b,u,m,t,l=wood
    box(x-27,y-57,56,57,b)
    for i in range(-27,27,6):column(x+i,y-67,6,63)
    box(x-20,y-52,42,52,b)
    box(x-16,y-46,34,46,a)
    dot(x,y-42,17,17,a)
    for i in [-29,23,-42,36]:
        column(x+i,y-63,7,63)
        for q in range(3):plank(x+i-1,y-6-q*4,9,4)
        box(x+i,y-44,7,4,t)
    if world:shoproof(x,y-88,33,awning)
    else:tiles(x,y-88,33,awning)
    for i in [-38,38]:
        draw(b,x+i,y-59,x+i,y-48)
        lantern(x+i,y-42)
    patch(a,x-26,y-63,x-6,y-95,x+6,y-95,x+26,y-63)
    draw(l,x-26,y-63,x-6,y-95,x+6,y-95,x+26,y-63)
    dot(x,y-78,12,12,m);dot(x,y-78,11,11,b);dot(x,y-78,9,9,l)
    for ang in range(0,12):
        spot(x+round(cos(ang*pi/6)*8),y-78+round(sin(ang*pi/6)*8),b)
    draw(a,x-5,y-82,x,y-78,x+5,y-80);spot(x,y-78,fire[0])
    plank(x-26,y-65,52,5)
    column(x-1,y-112,3,17)
    patch(awning[2],x+1,y-111,x+23,y-111,x+16,y-106,x+23,y-101,x+1,y-101)
    draw(l,x+4,y-108,x+10,y-106,x+4,y-104)
    for j in range(4):plank(x-16-j*3,y-17+j*4,33+j*6,5)
    draw(b,x,y-64,x,y-52);lantern(x,y-49)
    for j in range(3):
        q=y-37+6*j
        box(x-11,q,24,5,t);box(x-10,q,21,5,l)
        box(x-9,q+1,12,1,b);box(x-9,q+3,7,1,m)
        draw(a,x+6,q+1,x+8,q+2,x+6,q+3)
def shrine(x,y,magic):
    a,b,u,m,t,l=wood
    body=pal("322242 533661 765488 a36a96 ef84ac") if magic else teal
    for i in [-18,12]:
        column(x+i,y-49,6,48)
        box(x+i,y-48,6,8,body[3]);lantern(x+i+3,y-55)
    for j in range(3):plank(x-25+j*2,y-7-j*5,50-j*4,6)
    box(x-21,y-20,42,4,body[1])
    for j in range(-18,20,5):box(x+j,y-19,2,2,body[3])
    if magic:
        patch(a,x-18,y-32,x-5,y-30,x,y-26,x+5,y-30,x+18,y-32,x+16,y-23,x,y-20,x-15,y-23)
        patch(l,x-16,y-31,x-3,y-29,x,y-26,x+5,y-29,x+16,y-31,x+15,y-24,x,y-22,x-15,y-24)
        for i in [3,5,7]:
            draw(m,x-12,y-31+i,x-3,y-29+i)
            draw(m,x+12,y-31+i,x+3,y-29+i)
        patch(body[4],x,y-55,x+7,y-46,x,y-35,x-7,y-46)
        patch(l,x,y-55,x,y-38,x-5,y-47)
        light(x-1,y-49,3,7)
    else:
        dot(x,y-33,13,13,a);dot(x,y-33,12,12,body[1]);dot(x,y-33,11,11,body[3]);dot(x,y-33,10,10,body[2])
        box(x-6,y-48,13,4,t);box(x-5,y-49,11,2,m)
        for v in [-7,-9]:box(x+v,y-38,1,6,l)
        dot(x+1,y-33,6,3,l);patch(l,x-4,y-33,x-7,y-36,x-7,y-30)
        spot(x+4,y-34,a);light(x,y-34,3,3)
        dot(x+6,y-38,1,1,body[4]);spot(x+3,y-41,l)
        draw(m,x-4,y-50,x-4,y-54,x+5,y-54,x+5,y-49)
    fishsign(x,y-9,3 if magic else 4)
    for j in [-22,24]:grass(x+j,y,8)

