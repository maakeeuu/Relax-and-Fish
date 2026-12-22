"""Инвентарные изображения удочек. Порядок совпадает с RodCatalog."""
from pixels import *
paints=[
    "6b4132 a96843 d59454 f7cb71 632e33 aa3c2a f38046",
    "733f3a a36149 d49868 f7ce75 1c5752 509b52 b8e36a",
    "793c26 b36128 ef9933 ffd966 5f3938 e4872d ffe683",
    "572337 873d34 c56444 e69d4c 17514a 419365 b4c976",
    "573049 8a3743 c94d36 f79543 8d2431 f35535 ffe766",
    "313356 514886 638bd0 98c5ef 385a9e 5ec4ea cefff5",
    "363369 674685 8c75cc f0abe9 5145a1 93add9 ffe19b",
    "683548 b65f43 f29953 ffd979 63388c b95ca0 fface0",
    "54306a 8f3258 dc335a ff826b 93305b f14a52 ffd862",
    "373371 4262a4 5ac0c9 bffff2 365a9e 7fe7e7 fffffb",
    "894043 cd7956 faa648 ffee94 9d6543 ffc354 fffff8",
    "51203e 8b1945 d1233d ff4a38 9b112e f43535 ff9572",
    "2e2660 2c479b 3869d8 5dcfff 393394 6a9cfd f3fffb",
    "77323f ab5740 d18253 f2bb68 b75784 fe91b1 fffae9",
    "523145 9e3231 f15137 ffa73b 693866 bb819d fff1a6",
    "34306c 606e98 84b7d9 b6fbff 6243bb b6a0f4 ffffff"
]
def rod(i):
    p=palette("#abcdRSTwsgxG","211835 "+paints[i]+" fffcd8 9ee4e3 60527d 81bb68 336855")
    im=sprite(64,48,p)
    def line(key,*pts,w=1):stroke(im,p,key,pts,w)
    def poly(key,*pts):shape(im,p,key,pts)
    def mark(x,y,rows):brush(im,p,x,y,rows)
    def gem(x,y):mark(x-2,y-2,"..w. .wTd wTSSd dSSR .dR.")
    def spark(x,y):mark(x-2,y-2,"..T.. ..w.. TwwwT ..w.. ..T..")
    def leaf(x,y):mark(x,y,"....TT ..TSST .TSSSR SSRRR RR")
    def blossom(x,y):mark(x-3,y-3,".TT..TT. TTS.SSST .SSTSTS. .STdTS.. TSSSSSST .TS..ST.")
    def flame(x,y):mark(x-3,y-7,"...R... ..SR... ..SSR.. .RSSS.R .SSSTSS RSTTTSR RTTwTSR .RTTTR. ..RRR..")
    def handle(handlePts):
        line("a",*handlePts,w=5)
        line("c",*handlePts,w=3)
        line("d",*[(x-1,y) for x,y in handlePts])
    def spool(x,y):
        mark(x,y,"""
        ...aaaaaa
        ..acddddca
        .acdRRRSdca
        acdRSSTSRdca
        acdRSaaTSdca
        adRTaadaSTda
        adRSaddaRSda
        acdRSaaRSdca
        .acdRRRddca
        ..acddccca
        ...aaaaaa""")
        line("b",(x+6,y+5),(x+11,y+10),w=2)
        mark(x+9,y+8,".aa. adda abba .aa.")
    # Голень, кольца и верхний хлыст
    path=[
        [(18,30),(25,23),(33,17),(45,11),(54,8)],
        [(18,30),(27,22),(33,14),(41,10),(50,9)],
        [(18,30),(28,21),(40,13),(53,8)],
        [(18,30),(30,20),(41,14),(54,9)],
        [(18,30),(28,21),(38,15),(49,12),(55,12)],
        [(18,30),(27,21),(38,13),(45,10),(56,9)],
        [(18,30),(27,21),(38,14),(48,10),(54,9)],
        [(18,30),(28,20),(39,10),(47,7),(54,8)],
        [(18,30),(30,17),(39,14),(47,10),(54,10)],
        [(18,30),(28,21),(41,12),(56,6)],
        [(18,30),(28,20),(38,14),(49,10),(55,10)],
        [(18,30),(26,21),(32,15),(41,13),(52,14)],
        [(18,30),(27,22),(40,14),(54,7)],
        [(18,30),(27,22),(34,15),(42,11),(53,10)],
        [(18,30),(25,22),(36,15),(46,12),(54,12)],
        [(18,30),(28,19),(38,12),(48,9),(56,9)]
    ][i]
    tx,ty=path[-1]
    thread='g' if i in (0,1,3,11,13,14) else 's'
    line(thread,(tx,ty),(tx,30))
    if i>1:
        line(thread,*[(x+1,y+4) for x,y in path[:-1]],(tx,ty+1))
        for x,y in path[:-1]:mark(x,y+3,".aa. a..b .aa.")
    for j in range(len(path)-1):
        a,b=path[j:j+2]
        line("a",a,b,w=4 if j==0 else 3)
        line("c",a,b,w=2 if j==0 else 1)
        line("d",(a[0]-1,a[1]),(b[0]-1,b[1]))
    for x,y in path[1:-1]:
        line("R",(x-2,y-1),(x+1,y+2),w=2)
        line("T",(x-1,y-2),(x+2,y+1))
    handle([(5,42),(13,35),(19,29)])
    for x,y in [(5,42),(11,37),(18,30)]:
        line("R",(x-2,y-2),(x+2,y+2),w=2)
        line("T",(x-1,y-3),(x+3,y+1))
    if i>1:
        spool(14,29)
    elif i==0:
        line("a",(6,42),(12,36),w=4)
        line("b",(5,42),(10,37))
        line("b",(9,39),(11,37))
    else:
        line("c",(15,34),(18,37),(23,33))
        leaf(19,31)
    mark(tx-3,26,"..R.. .SSS. .STS. .TTT. .aaa. ..a..")
    mark(tx-4,32,"....s .s..s ss..s s...s sw.ws .sss.")
    if i==1:
        line("b",(26,22),(23,15),(26,11))
        leaf(25,7)
        leaf(20,14)
        leaf(36,6)
    if i==2:
        for x,y in [(25,18),(30,14),(35,10)]:
            mark(x,y,".TTT. TdSSd TdRSd .ddd.")
        mark(16,31,".TTT. TSddS TSaaS TSddS .TTT.")
    if i==3:
        line("a",(27,23),(26,14),(31,9))
        for x,y in [(26,17),(26,14),(30,11),(39,13)]:
            line("S",(x,y),(x-3,y-6))
            line("T",(x,y),(x+1,y-7))
            line("R",(x,y),(x+5,y-6))
        mark(41,16,".d. dcc dcb .b.")
    if i==4:
        flame(54,10)
        flame(19,37)
        line("S",(26,21),(34,13),(41,11))
        mark(50,24,".RRRRR. .ddddd. .STTTS. .SwwTS. .STTTS. .ddddd. .RRRRR.")
    if i==5:
        for x,y in [(19,28),(28,19),(35,14),(45,10)]:
            poly("R",(x,y),(x,y-8),(x+3,y-1))
            line("T",(x,y-8),(x+1,y))
        gem(55,28)
        gem(19,34)
    if i==6:
        mark(16,30,".TTTT. TwwwT. TwTTR. TTRRR. .TTT..")
        line("S",(10,35),(14,38),(23,35),(29,27))
        line("T",(11,36),(16,37),(23,34),(28,28))
        gem(41,8)
        line("S",(31,11),(39,13),(46,10),(49,6))
        mark(tx-2,26,".TTTT TTww. TTw.. .TTTT")
    if i==7:
        # harp strings
        line("a",(18,29),(25,28),(36,26),(43,19),(46,9),w=3)
        line("d",(18,29),(25,28),(36,26),(43,19),(46,9))
        for x,y,b in [(24,25,28),(28,22,27),(32,18,26),(36,15,25),(40,11,22),(43,9,17)]:
            line("T",(x,y),(x,b))
        gem(38,23)
        gem(19,34)
    if i==8:
        blossom(19,34)
        blossom(31,15)
        blossom(46,8)
        line("G",(25,21),(23,13),(26,7))
        mark(24,7,".SS. RSTR RSTR .RR.")
        line("x",(33,16),(40,9))
        blossom(54,28)
    if i==9:
        for x,y in [(20,27),(25,23),(31,18),(39,14)]:
            poly("R",(x,y),(x+3,y-9),(x+5,y-4),(x+3,y))
            line("T",(x,y),(x+3,y-9))
        gem(20,34)
        spark(55,6)
        gem(56,28)
    if i==10:
        for x,y in [(19,34),(28,19),(39,12),(55,9),(55,28)]:
            gem(x,y);spark(x,y)
        line("d",(24,19),(30,13),(36,12))
        line("T",(31,21),(40,16),(45,15))
    if i==11:
        poly("R",(29,18),(31,10),(35,6),(44,4),(39,9),(39,13),(43,17),(48,18),(42,20),(36,21))
        line("T",(31,16),(33,10),(39,6),(43,5))
        line("S",(40,7),(37,10),(37,14),(42,18),(46,18))
        mark(16,31,".TTTT. TS..RR SR.... SST... .STTT.")
    if i==12:
        for x,y in [(21,20),(27,17),(33,14)]:
            line("S",(x-4,y),(x+4,y-8))
            line("T",(x-1,y),(x+6,y-7))
        line("T",(39,11),(55,5))
        spark(53,8)
        gem(19,34)
    if i==13:
        line("b",(31,18),(29,12),(32,8))
        line("b",(42,10),(46,5),(48,5))
        for x,y in [(31,8),(37,14),(48,5),(19,34),(53,28)]:
            blossom(x,y)
        mark(22,16,".xG xxG .xG .xG")
        mark(39,7,".xxG GxxG ..GxG")
    if i==14:
        # amber lantern chamber at the tip
        mark(48,3,"""
        .....d
        ....ccc
        ...cbcbc
        ..ccbbbbc
        .aaaaaaaaa
        ..aTwTwTa
        ..aTwwTTa
        ..aTwwTTa
        ..aTwTwTa
        .addddddda
        ..aaaaaaa
        """)
        spark(45,9)
        spark(60,9)
        line("d",(24,20),(35,13),(45,10))
        mark(17,31,".TTTT. TwwwwT TwTTwT TwwwwT .TTTT.")
    if i==15:
        line("S",(10,41),(18,42),(23,39),(30,29),(35,24),(46,22),(51,19),(54,11))
        line("T",(10,42),(18,43),(23,40),(30,30),(35,25),(46,23),(51,20),(54,12))
        for x,y in [(30,29),(47,22),(55,8),(32,14)]:spark(x,y)
        gem(20,34)
    alpha=im.getchannel("A")
    out=sprite(64,48,p)
    for dx,dy in [(0,1),(1,0),(0,-1),(-1,0)]:
        out.paste(p["#"],(dx,dy,64+dx,48+dy),alpha)
    out.alpha_composite(im)
    return out

if __name__=="__main__":
    sheet("rods",[rod(i) for i in range(len(paints))],16)
