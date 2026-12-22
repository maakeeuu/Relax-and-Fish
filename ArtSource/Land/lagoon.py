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

