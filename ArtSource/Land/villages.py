def pine(x,y,h,snow):
    a,b,p,t,m,l=leaves
    column(x-3,y-h+h//11+6,7,h-h//11-6)
    for k in range(8,0,-1):
        cy=y-h+k*h//11
        w=round(h*.03+k*h*.028)
        z=round(h*.15+k*.5)
        for i in range(-w,w+1):
            q=cy+int(z*(abs(i)/w)**.7)+r(-1,1)
            u=x+i
            n=max(1,int((1-abs(i)/w)*14)+r(-2,4))
            box(u,q,1,n,a)
            box(u,q,1,max(1,n-k//2-1),b)
            if i>=-w*.7:
                box(u,q,1,min(n,r(4,8)),p)
            if r(1,3)!=1:box(u,q,1,r(1,4),t)
            if snow:
                box(u,q-2,1,r(3,6),m)
                box(u,q-2,1,r(1,3),l)
            elif r(1,4)==1:
                draw(m,u,q,u+(2 if i>0 else -2),q+3)
        if k==1:
            patch(p,x,cy-8,x-3,cy+9,x+3,cy+9)
            draw(l,x,cy-8,x,cy)
def cylinder_tree(x,y,h,w):
    a,b,p,t,m,l=leaves
    column(x-2,y-h+5,5,h)
    for i in range(h-13):
        v=y-h+i
        s=round(sin(i/(h-13)*pi)**.48*w)
        box(x-s,v,s*2+1,1,a)
        box(x-s+2,v,s*2-2,1,b)
        box(x-s//3,v,s,1,p)
        box(x+s//2,v,s//2,1,t)
        if i%2==0:
            k=x+r(-s,s)
            dot(k,v,r(1,3),r(2,5),pick([b,p,t]))
            box(x+s-1,v,2,2,m)
            if r(0,5)==0:spot(x+s,v,l)
def blossom(x,y,w):
    a,b,p,t,m,l=leaves
    dot(x,y,w,w//3,a)
    for k in range(-w,w,4):
        s=int(sqrt(w*w-k*k)*.4)
        u=x+k;v=y-s
        dot(u,y-s//2,r(3,7),r(1,5)+s//2,b)
        dot(u+r(-2,3),v+1,r(4,8),r(3,6),p)
        dot(u,v-1,r(3,7),r(3,5),t)
        for j in range(7):
            q=u+r(-5,5);z=v+r(-6,4)
            box(q,z,r(2,4),r(1,3),pick([p,t,m,m]));spot(q+2,z-1,pick([t,m,l]))
        if r(0,1):box(u,y+s//2,r(1,2),1,m)
def redmaple(x,y):
    a,b,p,t,m,l=wood
    patch(a,x-20,y,x-9,y-14,x-6,y-49,x-21,y-67,x-51,y-75,x-22,y-74,x-6,y-69,x+2,y-94,x+12,y-137,x+13,y-83,x+51,y-109,x+62,y-107,x+18,y-72,x+11,y-49,x+7,y-29,x+13,y-13,x+25,y)
    draw(p,x+13,y-9,x+5,y-39,x+10,y-73,x+29,y-92)
    draw(t,x+18,y-7,x+7,y-32,x+11,y-68,x+30,y-89)
    draw(m,x+14,y-70,x+40,y-88,x+57,y-105)
    for u,v,w in [(-38,-71,26),(-47,-102,34),(-11,-89,28),(33,-104,24),(69,-117,27),(45,-132,34),(-11,-131,35),(7,-151,27)]:
        blossom(x+u+r(-9,9),y+v+r(-7,7),w+r(-4,4))
def crescent(x,y,w,colors):
    a,b,p,t,l=colors
    for i in range(w*2+1):
        n=int(sqrt(w*w-(w-i)**2));u=x-n;v=y-w+i
        cut=int(sqrt(max(0,(w*.86)**2-(w-i-4)**2)))
        q=x+int(w*.4)-cut
        if not cut and i>=w and n<w*.8:q=x+n+1
        z=min(x+n+1,q)-u
        box(u,v,z,1,b);box(u+1,v,z-1,1,p)
        box(u+z-2,v,2,1,l)
        if z>3:box(u+2,v,z//3,1,t)
def stem(x,y,h,lean):
    a,b,p,t,m,l=leaves
    for i in range(h):
        k=round(x+lean*(i/h)**1.5+sin(i/21)*6)
        q=y-i
        w=round(4*(1-i/h))+2
        box(k-w,q,w*2,1,a);box(k-w+2,q,w,1,b);box(k+1,q,w-1,1,t)
        if i%13==0:
            z=1 if (i//13)%2 else -1
            patch(p,k,q,k+z*13,q-14,k+z*17,q-15,k+z*11,q-5)
            draw(m,k,q,k+z*14,q-12)
    return k,q
def poppy(x,y,w):
    a,b,p,t,l=awning
    for j in range(7):
        ang=j*pi*2/7
        u=x+round(cos(ang)*w*.62);v=y+round(sin(ang)*w*.46)
        dot(u,v,w//2,w//2,a)
        dot(u+1,v-1,w//2-1,w//2-1,b)
        dot(u+2,v-2,w//2-2,max(0,w//2-3),p)
        for i in range(7):
            z=r(-w//3,w//3);s=int(sqrt((w//2)**2-z*z))
            box(u+z,v-s,2,r(1,4),pick([t,t,l]))
    dot(x,y,w//2,w//3,b)
    dot(x,y,w//3,w//3,a)
    for i in range(15):
        u=x+round(cos(i*pi/7.5)*(w/3+1));v=y+round(sin(i*pi/7.5)*(w/3+1))
        draw(t,x,y,u,v);box(u,v,2,2,l)
    dot(x,y,w//5,w//5,wood[0]);dot(x+1,y-2,w//7,w//7,wood[2])
def halfdome(x,y,w,colors):
    a,b,p,t,l=colors
    for h in range(w):
        s=round(sqrt(w*w-h*h))
        box(x-s,y-h,s*2+1,1,a)
        box(x-s+3,y-h,s*2-4,1,b)
        box(x-s//2,y-h,s*3//2-2,1,p)
        box(x+s//4,y-h,s//2,1,t)
        box(x+s-2,y-h,2,1,l)
        if h%5==2:box(x-s+1,y-h,s*2-1,1,b)
        for i in [-2,-1,0,1,2]:
            u=x+round(s*i/3)
            box(u,y-h,1,1,b);spot(u+1,y-h,t)
    box(x-w,y,w*2,1,l)
def woodland():
    a,b,p,t,m,l=leaves
    for x,y in [(15,159),(204,157),(414,168),(554,161)]:
        if world==1:
            cylinder_tree(x-21,y,r(84,123),10)
            cylinder_tree(x+14,y,r(111,149),12)
            cylinder_tree(x+43,y,r(72,93),9)
        elif world in [2,4]:
            pine(x-26,y,r(94,117),world==4)
            pine(x+32,y,r(98,145),world==4)
            pine(x,y,r(138,173),world==4)
        elif world in [3,9]:
            redmaple(x,y)
            if world==9:
                for j in [-18,18,42,61]:
                    v=y-r(68,95)
                    draw(wood[4],x+j,v-27,x+j,v)
                    dot(x+j,v,2,2,wood[4]);light(x+j-1,v-1,3,3)
        elif world==5:
            for j in [-32,4,43]:
                u,v=stem(x+j//2,y,r(82,138),j)
                crescent(u,v,r(11,21),teal)
                dot(u+3,v,3,3,leaves[5]);light(u+2,v-1,3,3)
        elif world==6:
            for j in [-19,35,2]:
                h=r(76,144);u=x+j
                u,_=stem(u,y,h,9)
                w=r(16,28)
                for k in range(-w,w):
                    q=y-h+round((k/w)**2*10)
                    box(u+k,q,1,r(6,10),b)
                    box(u+k,q-3,1,r(3,5),t)
                    if k%3==0:box(u+k,q-1,2,4,m)
                    if k%4==0:box(u+k,q-4,2,1,l)
                draw(a,u-w,y-h+12,u,y-h+7,u+w,y-h+12)
                box(u-2,y-h+7,5,4,p)
                for k in range(3):box(u+r(-6,6),y-h+7,2,5,b)
        elif world==7:
            for j in [-30,37,8]:
                u,v=stem(x+j//2,y,r(64,103) if j<0 else r(100,136),j)
                poppy(u,v,r(14,26))
        elif world==8:
            for j in [-28,32,12]:
                h=r(64,103) if j!=12 else r(117,143)
                geode(x+j,y,16,h,(t,m,b,l))
                draw(l,x+j-6,y-h+41,x+j+12,y-h+23)
                draw(l,x+j-3,y-h+44,x+j+12,y-h+29)
                for _ in range(9):spot(x+j+r(-12,10),y-r(8,h-12),l)
            for i in range(5):geode(x+i*7,y,7,r(16,58),(p,t,a,l))
def snowcap(x,y,w):
    for i in range(w):
        h=3+int(sin(i*.32)*1.5)
        box(x+i,y-h,1,h+1,leaves[4])
        box(x+i,y-h,1,h-1,leaves[5])
        if r(1,7)==1:
            box(x+i,y,1,r(2,8),leaves[4]);spot(x+i,y+2,leaves[5])
def eaves(x,y,w,colors):
    a,b,p,t,l=colors
    patch(a,x-w,y-7,x-w+10,y-1,x-10,y-10,x,y-21,x+10,y-10,x+w-10,y-1,x+w,y-7,x+w-5,y+4,x-w+5,y+4)
    for i in range(-w,w):
        v=y-2-round((1-abs(i)/w)**2*15)-max(0,7-(w-abs(i))*.7)
        v=int(v)
        box(x+i,v,1,y+2-v,p if i%4!=0 else b)
        box(x+i,v,1,2,t if i%3 else l)
        if abs(i)>w-7:box(x+i,v+6,1,3,b)
    plank(x-w+4,y+1,w*2-8,4)
    box(x-1,y-25,3,12,wood[2]);dot(x,y-26,2,2,wood[4])
def shoproof(x,y,w,colors):
    a,b,p,t,l=colors
    if world==1:
        tiles(x,y,w,colors)
        for i in range(-w-10,w+8,7):
            box(x+i,y+22,6,6,wood[5] if i%2 else awning[3])
            dot(x+i+2,y+26,2,3,wood[5] if i%2 else awning[3])
        column(x-2,y-21,3,19)
        patch(awning[3],x+1,y-20,x+19,y-17,x+1,y-12)
        draw(wood[5],x+2,y-18,x+13,y-17)
    if world in [2,4]:
        w+=12
        patch(wood[0],x-w,y+26,x,y-12,x+w,y+26)
        for i in range(-w,w):
            k=y-13+int(abs(i)/w*37)
            box(x+i,k,1,y+26-k,b if i%6==0 else p)
            box(x+i,k,1,5,l if world==4 else wood[4])
            box(x+i,k+4,1,2,t)
            if world==4 and i%7==0:box(x+i,k+4,1,r(2,7),leaves[4])
        plank(x-w-2,y+24,w*2+4,5)
        dot(x,y+11,8,8,wood[0]);dot(x,y+11,6,6,wood[3])
        dot(x,y+11,5,5,fire[2]);light(x-3,y+8,7,7)
        box(x-1,y+5,2,12,wood[0]);box(x-5,y+10,11,2,wood[0])
        if world==4:snowcap(x-w-2,y+24,w*2+4)
    if world==3:
        eaves(x,y+7,w+5,colors)
        eaves(x,y+24,w+19,colors)
    if world in [5,6,9]:
        halfdome(x,y+24,w+9,colors)
        plank(x-w-12,y+25,w*2+24,5)
        column(x-1,y+7-w,3,8)
        if world==5:crescent(x,y-w+2,8,teal)
        if world==6:
            for j in [-w,w]:
                column(x+j-4,y-8,9,38)
                halfdome(x+j,y-1,7,colors)
                box(x+j,y-16,1,9,wood[5])
                box(x+j-2,y+5,5,12,fire[2]);light(x+j-1,y+6,3,10)
        if world==9:
            dot(x,y-w+2,5,5,wood[4]);dot(x,y-w+2,3,3,wood[5])
            for i in range(-w-6,w+9,9):
                box(x+i,y+23,4,4,wood[4]);spot(x+i+2,y+24,wood[5])
    if world==7:
        for i in range(-w-9,w+8,9):
            u=x+i;v=y+20-round(cos(i/w*1.6)*11)
            dot(u,v,8,11,leaves[1])
            patch(leaves[3],u-6,v,u,v-14,u+5,v,u,v+10)
            draw(leaves[4],u,v-14,u+1,v+6)
        poppy(x,y,15)
        plank(x-w-9,y+26,w*2+18,5)
    if world==8:
        for j in range(-w,w+1,8):
            geode(x+j,y+24,8,36-abs(j)//2,(colors[2],colors[3],colors[0],colors[4]))
        plank(x-w-10,y+25,w*2+20,5)
        for j in [-w-4,w+4]:box(x+j,y+29,1,8,colors[4])
def marketroof(x,y,w,colors):
    a,b,p,t,m,l=wood
    if world==1:
        column(x-20,y-25,3,25)
        patch(l,x-18,y-23,x-3,y-20,x-18,y-15)
    if world in [2,4]:
        plank(x-20,y-3,42,5)
        if world==4:snowcap(x-22,y-4,45)
        else:
            for i in [-13,12]:
                draw(b,x+i,y-5,x+i-4,y-12,x+i-1,y-10,x+i+2,y-14)
                draw(l,x+i,y-4,x+i-3,y-10)
    if world==3:eaves(x,y-1,w+5,teal)
    if world in [5,6,9]:halfdome(x,y-2,w-3,teal)
    if world==7:
        for i in range(-19,22,10):poppy(x+i,y-4,6)
    if world==8:
        for i in [-16,0,16]:geode(x+i,y,7,21 if i else 28,(teal[2],teal[3],teal[0],teal[4]))
def pillar(x,y):
    a,b,p,t,l=wood[:5]
    column(x-2,y-42,5,44)
    for j in range(3):box(x-3,y-11+j*2,7,1,t)
    plank(x-6,y-43,13,4)
    if world==3:
        plank(x-4,y-42,22,4)
        draw(b,x+11,y-40,x+11,y-34)
        dot(x+11,y-29,6,8,awning[0]);dot(x+11,y-29,5,7,awning[2])
        box(x+9,y-35,5,12,awning[3]);light(x+10,y-32,3,8)
        box(x+8,y-37,7,2,a);box(x+8,y-23,7,2,a)
        box(x+11,y-21,1,4,t)
    if world==5:
        crescent(x,y-50,9,teal)
        dot(x+2,y-51,3,3,teal[4]);light(x+1,y-52,3,3)
    if world==7:
        poppy(x,y-47,8);light(x-1,y-48,3,3)
        for j in range(3):
            u=1 if j%2 else -1
            q=y-16-j*7
            patch(leaves[3],x,q,x+u*7,q-3,x+u*10,q-10,x+u*4,q-7)
    if world==8:
        geode(x,y-42,5,18,(teal[2],teal[3],teal[0],teal[4]))
        light(x-1,y-54,3,9)
    if world==9:
        dot(x,y-49,8,8,b);dot(x,y-49,7,7,l);dot(x,y-49,6,6,teal[0])
        dot(x,y-49,3,3,wood[5]);light(x-1,y-50,3,3)
        box(x,y-61,1,5,t)
def season():
    if world==1:
        for x in [45,213,330,518,651,745]:
            for i in range(-8,8,4):
                u=x+i;v=161-r(5,13)
                draw(leaves[1],u,164,u,v)
                dot(u,v,2,2,leaves[4]);spot(u,v,wood[0])
        for x in [810,939]:
            box(x,103,1,20,wood[0])
            patch(awning[2],x+1,104,x+17,107,x+1,112)
            box(x+2,107,6,1,wood[5])
    if world in [2,4]:
        for x in [58,221,352,542,633,749]:
            for i in range(12):
                u=x+r(-10,10);v=163-r(1,6)
                dot(u,v,2,2,leaves[1]);spot(u,v,awning[3])
        if world==4:
            for i in range(0,747,22):snowcap(i,165,21)
            for x in [810,939]:snowcap(x-6,120,23)
            for x in [792,905,654]:snowcap(x-8,148,17)
            for x in range(750,966,39):snowcap(x-4,151,9)
    if world==3:
        for i in [51,301,533,759]:
            lanternpost(i,164)
            if i==759:continue
            u=i+70
            rope(i,124,70,-12,wood[1],8)
            for j in [16,34,50]:
                y=round(124-12*j/70+8*sin(j/70*pi))
                dot(i+j,y+5,4,6,awning[2]);box(i+j-1,y,3,10,awning[3]);light(i+j-1,y+2,3,6)
        for i in range(185):box(r(4,968),r(163,169),2,1,pick(leaves[3:]))
    if world>=5:
        for x in [43,216,321,436,545,636,750]:
            if world==5:
                for j in range(4):
                    u=x+r(-9,9);v=r(151,161)
                    box(u,v,1,166-v,leaves[1]);dot(u,v,2,2,teal[4])
            if world==6:
                halfdome(x,162,r(6,11),leaves[1:])
            if world==7:poppy(x,159,r(5,8))
            if world==8:geode(x,166,7,r(16,29),(teal[2],teal[3],teal[1],teal[4]))
            if world==9:
                for i in range(12):
                    u=x+r(-13,13);v=r(151,164)
                    dot(u,v,2,2,leaves[2]);spot(u,v,leaves[5])
        for x in range(759,968,39):
            box(x-3,165,7,1,teal[4]);box(x-1,176,3,3,teal[3]);spot(x,177,teal[4])
    if world==6:
        for x in [810,939]:halfdome(x+12,129,8,teal)

