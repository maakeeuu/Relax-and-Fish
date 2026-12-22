def beacon(x,y):
    a,b,p,l=house
    patch(a,x-14,y,x-9,y-56,x+7,y-56,x+12,y)
    patch(l,x-3,y,x-1,y-56,x+7,y-56,x+12,y)
    for i in [8,28,47]:
        w=12-i//12
        box(x-w,y-i-9,w*2,9,p)
        box(x-1,y-i-9,w,9,b)
    box(x-12,y-59,23,4,p);box(x-8,y-69,15,10,p);box(x-6,y-68,11,8,l)
    patch(p,x-10,y-69,x,y-79,x+9,y-69);box(x,y-86,1,7,p)
    for i in [-5,-1,3]:box(x+i,y-68,1,8,b)
    for i in range(-11,11,3):box(x+i,y-62,1,3,p)
    box(x-11,y-63,22,1,p)
    for j in [5,25,42]:box(x+1,y-j-5,2,5,a)
def sail(x,y,h):
    a,b,p,l=house
    draw(p,x,y,x,y-h)
    patch(l,x+2,y-h+1,x+h//3,y-3,x+1,y-4)
    patch(b,x-1,y-h+4,x-2,y-3,x-h//2,y-3)
    patch(p,x-h//2,y-2,x+h//2,y-2,x+h//3,y+1,x-h//4,y+1)
    box(x-3,y-h,4,2,p)
def pagoda(x,y):
    a,b,p,l=house
    box(x-19,y-22,39,22,a)
    for j,w in enumerate([20,17,14,11,8]):
        q=y-j*13-10
        box(x-w,q-10,w*2,14,a)
        box(x+3,q-10,w-3,14,b)
        for i in range(-w,w,4):box(x+i,q-5,1,6,l)
        patch(p,x-w-10,q-13,x-w,q-9,x-7,q-11,x,q-19,x+7,q-11,x+w,q-9,x+w+10,q-13,x+w+4,q-5,x-w-4,q-5)
        draw(b,x-w-10,q-13,x-w,q-9,x-7,q-11,x,q-19,x+7,q-11,x+w,q-9,x+w+10,q-13)
        box(x-w-2,q-5,w*2+5,1,p)
        for u in [-w-4,w+4]:box(x+u,q-5,2,3,l)
    box(x,y-101,1,24,p)
    for i in range(5):box(x-1-i//2,y-95+i*3,3+i,1,p)
def torii(x,y,a):
    for i in [-10,7]:box(x+i,y-27,3,28,a)
    box(x-15,y-20,31,2,a);box(x-17,y-28,35,3,a)
    draw(a,x-18,y-30,x-13,y-28,x+13,y-28,x+18,y-30)
    box(x-2,y-25,5,6,a)
def ruin(x,y,col):
    a,b,p,l=col
    for i in range(-28,29,8):
        h=33 if i!=12 else 18
        box(x+i,y-h,5,h,a)
        box(x+i+3,y-h,2,h,b)
        box(x+i-1,y-h,7,3,b);box(x+i-1,y-5,7,5,a)
        box(x+i-1,y-h+2,7,1,p)
    for i in range(3):box(x-32-i*2,y+3*i,68+i*4,3,a)
    box(x-31,y-38,41,5,p)
    box(x+17,y-38,19,5,p)
    box(x-30,y-39,41,1,b);box(x+16,y-39,19,1,b)
    patch(a,x-30,y-39,x+2,y-53,x+14,y-39)
    draw(l,x-31,y-39,x+2,y-53,x+15,y-39)
    dot(x+1,y-45,3,3,p);dot(x+1,y-45,2,2,b)
def castle(x,y,h):
    a,b,p,l=house
    for dx,z,w in [(-20,25,5),(21,30,6),(10,46,5),(-8,37,8),(2,h,7)]:
        u=x+dx;v=y-z
        box(u-w,v,w*2,z+20,p);box(u-w+2,v,w*2-3,z,a);box(u+1,v,w-1,z,b)
        if world==6:
            dot(u,v,w+1,w+1,a);dot(u+2,v-1,w-2,w,b)
            patch(b,u-w,v-2,u,v-14,u+w,v-2)
            box(u,v-19,1,12,a)
        else:
            patch(p,u-w-1,v,u,v-w*3,u+w+1,v)
            patch(b,u+1,v,u,v-w*3,u+w,v)
            draw(l,u,v-w*3,u+w+1,v)
        box(u-w-1,v,w*2+2,3,p);box(u-w,v,w*2,1,l)
        for i in range(6,z-3,6):
            box(u-2,v+i,1,3,l);box(u+2,v+i,1,3,l)
def skyrock(x,y,z):
    a,b,p,l=house
    w=z//2
    patch(p,x-w,y,x+w,y,x+w//2,y+w//2,x,y+w,x-w//2,y+w//2)
    patch(a,x,y,x+w,y,x+w//2,y+w//2,x,y+w,x+w//4,y+w//3)
    draw(l,x-w,y,x+w,y)
    for q in range(-w,w,4):
        k=max(1,int(sqrt(1-(q/w)**2)*w*.36))
        box(x+q,y-k,4,k,p)
        box(x+q,y-k,4,2,a)
        if r(0,4)==0:draw(b,x+q,y+2,x+q,y+r(4,23))
def geode(x,y,w,h,body):
    a,b,p,l=body
    patch(a,x-w,y-13,x+3,y-h,x+w,y-h+14,x+w,y,x-w,y)
    patch(b,x-2,y-8,x+3,y-h,x+w,y-h+14,x+w,y)
    patch(p,x-2,y,x-w,y,x-w,y-13,x+3,y-h)
    draw(l,x-w,y-14,x+3,y-h,x+w,y-h+14,x+w,y-2)
    draw(b,x-2,y-1,x+3,y-h)
    draw(l,x-3,y-h+21,x+1,y-h+18)
    if h>34:
        patch(mix(b,l,.22),x+3,y-h+3,x+w-1,y-h+15,x+2,y-h+22)
        patch(mix(p,b,.15),x+2,y-h+2,x+1,y-h+22,x-w//2,y-h//2)
        patch(mix(p,a,.4),x-2,y,x-w+1,y-12,x-w//3,y-h//2)
        draw(l,x+2,y-h+22,x+w-1,y-h+14)
        draw(mix(l,b,.6),x+1,y-h+26,x+w-1,y-h+18)
        draw(mix(b,p,.34),x-4,y-8,x-w//2,y-14)
        for j in range(4):
            u=x+w//3+j%2*4;v=y-h+28+j*4
            box(u,v,1,2,mix(b,l,.65))
def blank_range(path,shade,texture=None):
    points=profile(path,5)
    for x,y in enumerate(points):
        box(x,y,1,185-y,shade)
        if texture:texture(x,y,shade)
def spines(x,y,s):
    if r(1,3)==1:fir(x,y+3,r(5,14),s)
def grove(x,y,s):
    if x%4==0:dot(x,y,r(4,9),r(2,7),s)
def floating_orchard(x,y,w):
    a,b,p,l=house
    h=w//2
    box(x-1,y-w,3,w,a)
    for i in range(-h,h,2):
        j=round(sqrt(h*h-i*i))
        box(x+i,y-w-j,2,j*2,p);box(x+i,y-w-j,2,j//2,a)
        if i%4==0:box(x+i,y-w-j,2,3,b)
    for j in range(6):
        u=x+round(cos(j*pi/3)*h*.72);v=y-w+round(sin(j*pi/3)*h*.58)
        dot(u,v,h//2,h//2,p)
        dot(u+1,v-1,h//2-1,h//2-1,a)
        dot(u+1,v-h//4,h//3,h//3,b)
    dot(x+1,y-w,h//2,h//2,p)
    for j in range(8):spot(x+round(cos(j*pi/4)*h*.38),y-w+round(sin(j*pi/4)*h*.38),b)
    box(x,y-w-2,3,4,l)
def ravine(x,y,w,h):
    a,b,p,l=house
    for i in range(w):
        f=x+i
        box(f,y,1,h,pick([far[2],far[1],far[2],far[2]]))
        box(f,y+r(1,h-8),1,r(2,10),b if world==6 else l)
        if i%3==0:dot(f,y+h-1,r(2,4),r(2,5),far[1])
    box(x,y-1,w,1,far[1])
def skyline():
    if world==0:return distant()
    layer(960)
    a,b,h,p,f,q,s=far
    if world==1:
        peakline([(0,90),(102,132),(123,99),(197,118),(231,89),(279,93),(289,102),(315,97),(347,122),(405,138),(519,146),(552,130),(590,76),(625,114),(666,117),(686,132),(710,84),(755,80),(809,138),(888,117),(960,98)],a,b,h)
        blank_range([(0,98),(57,90),(113,120),(163,98),(195,130),(257,145),(286,109),(335,107),(379,136),(423,146),(533,160),(609,139),(642,101),(664,102),(693,124),(762,135),(810,116),(853,112),(890,134),(960,139)],p)
        for x,y in [(86,120),(337,130),(629,129)]: 
            for k in range(17):hamlet(x+r(-45,40),y+r(-5,17),house)
        beacon(406,146)
        for x in [57,215,261,570,746,835]:sail(x,164,r(15,35))
        for x,y,w in [(465,168,26),(511,170,41),(493,168,17)]:sail(x,y,w)
        outline=[(0,142),(36,127),(87,131),(223,166),(291,141),(338,136),(392,143),(408,135),(460,172),(533,174),(601,137),(658,128),(734,161),(810,165),(877,148),(960,128)]
    elif world in [2,4]:
        ridges=[(0,106),(26,88),(59,109),(96,66),(172,115),(215,93),(266,124),(333,65),(384,97),(419,48),(478,117),(505,133),(569,80),(593,107),(606,99),(649,60),(734,112),(791,74),(855,120),(918,72),(960,111)]
        if world==4:ridges=[(0,100),(24,75),(85,128),(157,53),(211,88),(305,123),(340,82),(373,103),(405,75),(454,108),(491,130),(544,117),(599,48),(640,82),(699,40),(748,111),(819,80),(900,112),(960,77)]
        peakline(ridges,a,h,b)
        for i in range(1,len(ridges)-1):
            x,y=ridges[i];u,v=ridges[i-1];m,n=ridges[i+1]
            if y>=v or y>=n:continue
            w=x-u;z=m-x
            patch(b,x,y-2,x+z//2,y+(n-y)//2,x+z//5,y+(n-y)//5+8,x+5,y+9,x-2,y+22,x-6,y+11,x-w//4,y+(v-y)//4+8,x-w//5,y+(v-y)//5)
            patch(h,x,y-1,x-2,y+21,x-6,y+10,x-w//3,y+(v-y)//3)
            draw(b,x-1,y-2,x-6,y+7,x-18,y+13,x-20,y+18)
            draw(b,x+5,y+9,x+17,y+21,x+26,y+24)
        if world==2:
            blank_range([(0,103),(186,137),(263,106),(312,127),(381,107),(438,119),(503,146),(589,121),(632,94),(731,132),(807,94),(960,133)],p,spines)
            for x,y,w,hg in [(195,127,11,44),(369,108,23,60),(435,120,7,43),(639,91,17,72),(686,119,9,38)]:ravine(x,y,w,hg)
            for x in [395,421,553,756,276,226,137]:
                for j in range(4):hamlet(x+j*8,146,house)
        else:
            for x in [133,227,360,382,426,574,602,645,739,801,917]:
                geode(x,169,r(11,25),r(36,68),(p,h,f,b))
            castle(388,149,58)
        outline=[(0,134),(36,105),(87,123),(223,166),(291,131),(332,121),(379,163),(408,137),(487,169),(542,171),(601,137),(602,119),(652,166),(734,149),(810,165),(877,131),(960,112)]
    elif world==3:
        peakline([(0,110),(116,84),(170,118),(228,63),(310,112),(362,103),(431,127),(506,132),(570,101),(635,59),(712,133),(802,93),(855,118),(960,65)],a,b,h)
        blank_range([(0,144),(138,121),(213,127),(304,98),(342,141),(398,112),(435,132),(507,152),(599,125),(636,137),(727,94),(904,148),(960,111)],p,grove)
        pagoda(401,141)
        for x in [103,267,302,361,431,578,628,680,749,855]:
            for i in range(6):hamlet(x+r(-16,17),r(139,152),house)
        for x in [146,349,531,764]:torii(x,171,f)
        d.arc((445,139,513,171),180,360,fill=f,width=4)
        d.arc((445,133,513,165),180,360,fill=p)
        for i in range(-30,31,5):
            y=int(149-16*sqrt(1-(i/34)**2))
            box(479+i,y,1,7,p)
        outline=[(0,118),(119,162),(197,131),(242,142),(289,121),(317,147),(372,130),(422,141),(477,170),(552,166),(615,145),(660,129),(728,150),(810,133),(899,131),(960,142)]
    else:
        blank_range([(0,108),(85,142),(182,128),(232,98),(328,126),(386,118),(453,157),(516,145),(603,99),(694,125),(784,136),(831,103),(960,136)],a)
        if world==5:
            for x in [49,191,329,369,493,524,610,651,784]:
                skyrock(x,r(95,122),r(12,28))
            skyrock(419,116,75)
            ruin(417,106,house)
            for x in [141,316,597,739]:
                y=r(124,138)
                skyrock(x,y+5,84)
                ruin(x,y,house)
        if world==6:
            for x in [37,162,183,240,318,372,440,555,586,640,734,790,873]:
                castle(x,r(138,162),r(32,59))
            castle(411,136,68)
            for x in [70,431,650]:ravine(x,131,12,39)
            for base in [28,141,291,396,501,606,711,847]:
                for j in range(7):
                    u=base+j*15
                    box(u,147,15,4,house[0]);box(u,147,15,1,house[1])
                    box(u,151,3,33,house[0]);box(u,151,1,31,house[1])
                    d.arc((u+2,150,u+15,165),180,360,fill=house[0],width=2)
        if world==7:
            for x,y,z in [(25,120,55),(191,91,36),(260,112,29),(349,118,49),(421,116,66),(463,92,21),(507,109,14),(549,80,31),(630,121,43),(769,101,46),(846,105,24)]:
                skyrock(x,y,z)
                floating_orchard(x,y-z//6,z//2+6)
        if world==8:
            for x in [160,205,252,297,330,364,378,426,477,568,613,640,689,721,770,895]:
                geode(x,r(145,164),r(12,29),r(37,71),(p,h,f,b))
            geode(396,146,27,105,(p,h,f,b))
            geode(599,132,19,91,(p,h,f,b))
            for x in [113,243,430,635,754]:castle(x,151,35)
        if world==9:
            for x in [148,423,675,899]:
                for rad in [43,48,53]:
                    d.arc((x-rad,108-rad,x+rad,108+rad),0,360,fill=p,width=3)
                    d.arc((x-rad,108-rad,x+rad,108+rad),216,338,fill=b)
                for k in range(20):
                    ang=k*pi/10
                    u=x+round(48*cos(ang));v=108+round(48*sin(ang))
                    dot(u,v,3,3,p);dot(u,v,1,1,house[3])
                skyrock(x,115,41)
                dot(x,89,13,13,p);dot(x,89,10,10,h);dot(x,89,7,7,b);dot(x,89,3,3,house[3])
            for x in [165,210,312,379,461,582,625,720,790]:castle(x,r(138,147),r(37,48))
        outline=[(0,120),(101,147),(213,166),(267,138),(310,141),(354,154),(393,147),(446,166),(490,178),(551,154),(617,135),(671,165),(710,139),(767,161),(821,138),(901,156),(960,117)]
    blank_range(outline,f,spines if world in [2,4] else grove)
    for x in range(0,960,2):
        y=round(163+sin(x/22+world*2)*6+sin(x/56+world)*6+max(0,1-abs(x-492)/57)*17)
        box(x,y,2,186-y,q)
        if (x<435 or x>556) and world in [2,4,5]:fir(x,y+6,r(9,24),q,f)
        elif r(0,2)==1 and (x<435 or x>556):
            dot(x,y,6,6,q)
            if r(1,5)==1:box(x,y-7,r(2,5),2,f)
    for x in range(0,960,2):
        y=round(176+sin(x/21)*3+sin(x/41+world)*3)
        dot(x,y,r(3,8),r(2,6),s)
        box(x,y,2,185-y,s)
        box(x,y-r(1,4),r(1,6),1,pick([q,f]))
        if x%6==0:box(x,r(179,183),r(2,6),1,q)
    if world in [1,2,3]:
        for x,y,w in [(457,69,3),(466,64,3),(477,65,2),(449,75,2),(282,84,2),(276,89,3),(265,90,2)]:
            draw(f,x-w,y-1,x-1,y,x,y+1,x+1,y-1,x+w,y-2)
    save('far')
