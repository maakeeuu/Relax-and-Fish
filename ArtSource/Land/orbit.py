def stars(n):
    for i in range(n):
        x=r(3,476);y=r(1,111)
        t=mix(im.getpixel((x,y)),pick(['faf2b4','bde8ff','ffe3ff']),r(2,8)*.1)
        if i%29==0:
            draw(t,x-1,y,x+1,y);draw(t,x,y-2,x,y+2)
            spot(x,y,'fffacb')
        else:spot(x,y,t)
def aurora(x,y,t,u):
    for i in range(0,480):
        k=y+round(11*sin((i-x)*.025)+6*sin((i-x)*.05))
        z=r(17,29)+int(15*sin(i/23))
        for j in range(z):
            v=k-j
            if v<0:break
            col=mix(t,u,j/z)
            glow=(1-j/z)**2*(.37+.26*sin((i-x)/37))
            spot(i,v,mix(im.getpixel((i,v)),col,glow))
def moon(x,y,R,colors,style):
    a,b,p,t,l=colors
    # Draw opaque sphere with a diagonal phase boundary and rim light.
    for i in range(-R,R+1):
        m=int(sqrt(R*R-i*i))
        for j in range(-m,m+1):
            f=sqrt(R*R-i*i-j*j)/R
            g=.93*i/R-.15*f-.48*j/R
            if style=='gas':
                v=round(.25*i+j+4*f)
                zone=(v+64)%49
                s=gradient([(0,t),(7,p),(8,b),(12,b),(17,t),(18,l),(22,t),(29,p),(31,t),(41,b),(48,p)],zone)
                color=mix(s,a,max(0,-g)*.65)
            elif style=='night':
                color=mix(a,b,.2+g*.3)
            else:
                color=mix(a,b,min(1,f))
                if g>-.2:color=p
                if g>.05:color=t
                if g>.4:color=l
            if f<.21:color=mix(color,l,.65 if g>0 else .19)
            spot(x+i,y+j,color)
    if style=='moon':
        for i,j,z in [(-18,-31,5),(-12,-27,2),(11,-20,7),(16,-13,4),(-22,5,10),(-13,15,3),(-7,17,5),(21,26,6),(26,16,2),(-9,33,3),(34,6,3)]:
            if abs(i)+z>R or abs(j)+z>R:continue
            u=x+i;v=y+j
            g=im.getpixel((u,v))
            dot(u,v,z,z,mix(g,l,.55))
            dot(u+1,v-1,z,z,mix(g,a,.32))
            dot(u,v,z//2,z//2,mix(g,b,.25))
    if style=='night':
        for i in range(8):
            d.arc((x-R-i,y-R-i,x+R+i,y+R+i),0,360,fill=mix(t,p,i*.125))
            if i>=4:d.arc((x-R-i,y-R-i,x+R+i,y+R+i),42,183,fill=mix(p,b,i*.125))
        d.arc((x-R,y-R,x+R,y+R),198,355,fill=l,width=3)
def ring(x,y,radius,tilt,front,colors):
    for offset,color in colors:
        R=radius+offset
        prev=None
        for j in range(260):
            angle=pi*j/259+(0 if front else pi)
            u=round(cos(angle)*R)
            v=round(sin(angle)*R*.15+u*tilt)
            if prev:
                draw(color,*prev,x+u,y+v)
            prev=(x+u,y+v)
def halos(x,y,R):
    for i in range(R,190):
        f=i-R+1
        color=mix('ffeaae','ad75bf',f/150)
        for k in range(8):
            a=pi*.05*k+.65
            u=x+round(i*cos(a+i*.02))
            v=y+round(i*sin(a+i*.02)*.32)-round((u-x)*.23)
            if 0<=u<480 and 0<=v<135:
                spot(u,v,mix(im.getpixel((u,v)),color,r(3,9)/10))
                spot(u+r(-4,4),v+r(-4,4),mix(im.getpixel((u,v)),color,.25))
def ribbons():
    # Long stellar streamers.
    for y,tilt,shade,light in [(68,-.18,puff[0],puff[3]),(74,-.18,puff[1],puff[2]),(88,.11,puff[1],puff[3])]:
        for x in range(0,480):
            q=round(y+sin(x*.029)*7+(x-225)*tilt)
            for i in range(r(8,16)+int(sin(x*.07)*5)):
                v=q-i
                if v<0:continue
                f=(sin(x*.01+v*.03)+1)*.4
                spot(x,v,mix(im.getpixel((x,v)),mix(shade,light,i/15),f))
            if r(0,6)==0:box(x,q+r(-9,0),r(2,6),1,shade)
def upper():
    if world==0:return heavens()
    layer(480)
    for y in range(270):box(0,y,480,1,gradient(sky,y))
    if world==1:
        nimbus(19,61,[(-7,-17,26,33),(15,-15,22,25),(54,-6,32,14),(89,-3,26,8),(131,-3,16,7)],puff)
        nimbus(382,87,[(8,0,9,5),(32,-4,26,10),(58,-12,20,14),(85,-21,23,21),(100,-9,24,17)],puff)
        nimbus(174,24,[(5,1,22,5),(39,-2,21,9),(64,1,18,4)],puff)
    if world==2:
        nimbus(44,91,[(-22,-29,36,37),(14,-13,24,20),(46,-9,12,17),(58,-12,26,15),(96,-5,18,10)],puff)
        nimbus(351,55,[(8,0,16,6),(27,-6,20,15),(57,-2,24,9),(97,-6,25,16),(122,-8,24,17)],puff)
    if world==3:
        nimbus(0,71,[(6,-11,33,22),(49,-4,21,16),(76,1,24,6),(112,1,16,7)],puff)
        nimbus(390,28,[(3,1,15,5),(21,-6,16,10),(38,-8,17,14),(66,-15,22,22),(82,-32,23,20),(103,-24,24,16)],puff)
        for j in range(29):
            x=r(36,455);y=r(17,97);z=r(1,2)
            box(x-z,y-z,z*2,z*2+1,'df535b')
            box(x,y-z+1,z,z*2,'ffd698')
            spot(x,y+z+1,'963b53')
    if world==4:
        aurora(45,28,'88ffe3','57aef8');aurora(130,53,'82fff4','9877ef')
        nimbus(0,96,[(6,-11,33,22),(49,-4,21,16),(76,1,24,6),(112,1,16,7)],puff)
        stars(92)
    if world<5:
        for i in range(21):
            x=r(33,443);y=r(15,102)
            w=r(3,21)
            for k in range(4):
                box(x+r(-3,4),y+r(-2,1),r(3,w),1,pick(puff[1:4]))
        save('sky');return
    if world==5:
        stars(344)
        moon(199,55,46,pal("27265d 635faf 9c9ad0 d6d8fb fff7eb"),'moon')
        moon(259,22,9,pal("27265d 7771bd adbde8 d6d8fb fff7eb"),'moon')
        nimbus(66,86,[(-30,-12,30,20),(10,-9,18,16),(28,-16,16,21),(46,-10,24,15),(84,0,28,8)],puff)
        nimbus(380,75,[(0,1,15,5),(37,-2,23,8),(66,-11,19,15),(99,-8,24,22)],puff)
    if world==6:
        stars(267)
        rings=[(0,'fcce81'),(1,'f6a15c'),(2,'f99c5e'),(3,'e8846a'),(4,'cf656a'),(5,'a74369'),(7,'ffb169'),(8,'e17865'),(11,'ffc97e'),(15,'f9996e')]
        ring(184,52,94,-.22,False,rings)
        moon(184,52,42,pal("5e254f 9b3763 e46955 f9a74b ffde85"),'gas')
        ring(184,52,94,-.22,True,rings)
        moon(398,63,18,pal("631954 8c355d ce544b ee8a52 ffd583"),'moon')
        for q in range(9):box(12+q*58,r(88,113),r(22,68),1,pick(puff[1:4]))
    if world==7:
        ribbons()
        stars(371)
        moon(372,66,34,pal("45124e 771349 ac2147 fe5c4a ffc573"),'gas')
        for i in range(5):nimbus(i*86,99+r(-4,5),[(1,-1,18,6),(31,-9,22,14),(56,1,21,6)],puff)
    if world==8:
        aurora(142,71,'66ffec','d583ed');aurora(382,48,'65fbff','77ebf6')
        stars(335)
        for x,y,R in [(172,32,12),(228,47,19),(251,18,5),(196,27,3),(186,52,7)]:
            moon(x,y,R,pal("102661 2a4387 4186bd 69cae5 bdffff"),'moon')
        for x,y,h in [(110,40,9),(350,18,19),(274,27,9),(421,35,7),(152,62,18),(64,31,16)]:
            draw('aadfee',x,y,x-h*2,y+h)
            draw('d7ffec',x-h,y+h//2,x-h*2,y+h)
    if world==9:
        ribbons()
        stars(572)
        halos(199,54,30)
        moon(199,54,28,pal("0c0b29 342061 b4639d f8bb6b fff8be"),'night')
        ring(199,54,68,-.23,True,[(1,'efa369'),(2,'ffce76'),(6,'ffd89a')])
        for x,y,z in [(60,24,4),(146,31,3),(315,49,6),(371,20,5),(392,57,3),(431,40,7),(270,25,3)]:
            draw('ec9a92',x,y-z,x,y+z);draw('fddc8b',x-z+1,y,x+z-1,y)
            dot(x,y,1,1,'fffeb6')
    save('sky')
