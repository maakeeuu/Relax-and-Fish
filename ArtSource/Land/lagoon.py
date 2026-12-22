def kelp(x,y,h,n,shade,tips):
    u=x;v=y
    freq=r(4,8)
    for i in range(h):
        p=x+round(sin(i/freq)*n+i*.05)
        q=y-i
        draw(shade,u,v,p,q)
        if i%5==1:
            w=1 if i%2 else -1
            patch(shade,p,q,p+4*w,q-4,p+w,q-1)
            spot(p+4*w,q-4,tips)
            draw(shade,p,q,p-3*w,q-3)
        if i%7==1:spot(p,q,tips)
        u,v=p,q
def coral(x,y,h,n,a,b,arms=2):
    if h<3:return
    q=x;v=y
    for i in range(h):
        k=x+round(i/h*n+sin(i/3)*1.3);u=y-i
        draw(a,q,v,k,u);draw(a,q+1,v,k+1,u)
        if i%2==0:spot(k+1,u,b)
        if arms>0 and i in [h//3,h//2]:
            coral(k,u,r(h//3,h//2+2),r(2,7)*(1 if i==h//3 else -1),a,b,arms-1)
        v=u;q=k
    dot(q,v,1,1,b)
def shelf(x,y,w,bg,shadow,rim,highlight):
    patch(bg,x-w,y+3,x-w//2,y-2,x+10,y-2,x+w,y+5,x+w-5,y+18,x+7,y+24,x+2,y+36,x-9,y+52,x-w,y+56)
    patch(shadow,x-w,y+17,x-w//2,y+10,x+4,y+12,x+w,y+6,x+w-5,y+18,x+7,y+24,x+2,y+36,x-9,y+52,x-w,y+56)
    for i in range(-w,w,4):
        h=r(2,max(3,min(19,w-abs(i))))
        v=y+int(i/w*3)
        patch(bg,x+i,v,x+i+5,v,x+i+4,v+h-3,x+i,v+h)
        box(x+i,v,r(3,8),1,rim)
        spot(x+i+r(1,4),v+1,highlight)
        if r(1,4)==1:box(x+i,v+r(2,5),r(1,4),1,rim)
def submerged(x,y,right):
    a,b,h,p,t,u,v=reef
    dark=(*a,170);stone=(*b,184);rim=(*h,178);glint=(*t,162);warm=(*v,166)
    if world==1:
        # Half-buried anchor and chain.
        draw(dark,x+7,y-42,x+8,y-10)
        draw(rim,x+8,y-42,x+9,y-10)
        draw(stone,x-3,y-17,x+8,y-10,x+20,y-16)
        draw(rim,x-3,y-18,x+8,y-11,x+20,y-17)
        box(x-1,y-31,18,3,dark)
        box(x,y-31,16,1,rim)
        dot(x+7,y-40,4,4,dark)
        dot(x+7,y-40,2,2,rim)
        for i in range(7):
            d.ellipse((x-i*3+5,y-46-i*2,x-i*3+8,y-41-i*2),outline=stone)
        for q in [-3,20]:
            patch(stone,x+q,y-22,x+q-4,y-15,x+q+4,y-15)
    if world==2:
        for i in range(-4,28,5):
            q=y-r(13,49)
            box(x+i,q,2,y-q,stone)
            for j in range(q,y,7):
                patch(rim,x+i,j,x+i+4,j-4,x+i+2,j+3)
                patch(rim,x+i,j,x+i-5,j-3,x+i-2,j+2)
            spot(x+i,q,glint)
    if world==3:
        torii(x+6,y-2,stone)
        draw(rim,x-11,y-32,x-5,y-30,x+21,y-30,x+24,y-32)
        for j in [x-7,x+19]:
            box(j,y-27,1,7,rim)
            dot(j,y-18,2,3,(*u,161))
            box(j,y-19,1,3,warm)
    if world in [4,8]:
        for i in [-5,18,5]:
            q=x+i;k=y-r(20,53)
            patch(stone,q-7,y,q-4,k+4,q,k,q+6,k+7,q+7,y)
            patch(rim,q+6,y,q+1,k,q+6,k+7)
            draw(glint,q-4,k+4,q,k,q+6,k+7)
            if world==8:draw(glint,q,k+15,q+6,k+9)
    if world==5:
        for i in [-8,10]:
            q=x+i;z=y-r(25,36)
            box(q,z,8,y-z,stone);box(q+5,z,2,y-z,rim)
            box(q-3,z-3,14,5,stone)
            box(q-3,z-4,14,1,rim)
            for j in range(3):box(q+2*j,z,1,y-z,dark)
    if world==6:
        for i in [-8,12,2]:
            q=x+i;z=y-r(15,35)
            box(q,z,3,y-z,stone)
            dot(q,z,8,7,rim);dot(q,z,6,5,stone);dot(q,z,3,3,(*u,133))
            draw(glint,q-10,z+3,q+10,z-3)
    if world==7:
        for i in [-6,13,5]:
            q=x+i;z=y-r(17,36)
            box(q,z,2,y-z,stone)
            for j in range(6):
                dot(q+round(cos(j*pi/3)*4),z+round(sin(j*pi/3)*4),3,3,(*u,130))
            dot(q,z,3,3,dark);spot(q,z,warm)
    if world==9:
        for z in [8,12,16]:
            d.arc((x-z+3,y-z-18,x+z+3,y+z-18),0,360,fill=stone,width=2)
            d.arc((x-z+3,y-z-18,x+z+3,y+z-18),189,320,fill=rim)
        for j in range(8):
            u=x+3+round(cos(j*pi/4)*12);v=y-18+round(sin(j*pi/4)*12)
            dot(u,v,1,1,warm)
        dot(x+3,y-18,4,4,(*t,109))
def edge(right):
    side=layer(480,540)
    a,b,h,p,t,u,v=reef
    shadow=(*a,75);bg=(*b,100)
    for i in range(540):
        f=i/540*pi*2
        q=int(42+sin(f*3)*21+sin(f*6+int(right))*16+cos(f*11)*11+sin(f*44)*2)
        box(0,i,q,1,shadow)
        z=int(27+sin(f*4)*12+cos(f*8+int(right))*7+sin(f*21)*2)
        box(0,i,z,1,bg)
    for y in ([115,239,386,479] if right else [145,278,372,481]):
        x=r(3,24)
        for k in range(3):kelp(x+r(3,25),y,r(33,89),r(-5,5),(*h,131),(*t,134))
        if world and (y in [239,372] or (world in (2,4,8) and y in [115,481])):submerged(x,y,right)
        shelf(x,y,r(16,43),(*b,142),(*a,151),(*h,143),(*p,124))
    for y in ([184,416] if right else [107,332,459]):
        x=r(6,24)
        for k in range(5):kelp(x+r(-12,10),y,r(22,66),r(-4,4),(*p,187),(*t,202))
        for k in range(3):coral(x+r(-6,13),y,r(14,32),r(-9,9),(*u,186),(*v,206))
        shelf(x-7,y,26,(*b,219),(*a,218),(*h,214),(*t,160))
        for k in range(23):
            dx=x+r(-19,13)
            dy=y+r(-3,4)
            dot(dx,dy,r(1,4),r(1,2),(*h,198))
            spot(dx+1,dy-1,(*t,180))
    for _ in range(20):
        x=r(11,84);y=r(10,520)
        if r(0,1):dot(x,y,1,1,(*h,126))
        spot(x,y-1,(*t,137))
    return side.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if right else side
def below():
    water=layer(480,540)
    water.alpha_composite(edge(False))
    water.alpha_composite(edge(True))
    use(water)
    save('reef')
    if work.exists():
        test=Image.new("RGBA",water.size,"#266282")
        test.alpha_composite(water);test.save(work/f'lagoon{world}.png')

