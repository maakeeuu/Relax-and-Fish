"""Рыбы в профиль. Каждая фигура задаётся узлами пиксельных кистей на холсте 48 × 32."""
from pixels import *

silk="244760 33748a 62b0ac b2dccc fcffdc a13f48 f5764d ffd063"
reed="2d555a 538258 a6b55e e3db78 fff3bd b64237 fd7439 ffb63c"
ochre="793943 a35337 df883e ffc256 fff5a9 613150 9f3953 ee6353"

river="2b3f5b 3f647a 779e9d c0d9c9 f7ffea 883746 e57069 ffbea1"
rust="693246 995148 cc7351 f6b675 ffe7a4 404163 659595 8edbb3"
pearl="3f345a 65577d 9883ad cabad5 fde9df 79344c d85d65 ffa56b"
fern="214353 277569 5aac7d 9cde94 f6efbb 733953 e09e52 ffd875"
lake="263462 335395 468fbd 7fcee6 d0fff8 a73c49 f68257 ffd572"
foam="1e3c60 23579a 3fa8cb 79e9e9 f2fffa 4361a2 6ac8dd fffbd4"
coral="7d2c50 bc3456 ed5e63 ffad8a fff3c8 843773 da69aa ffb5d0"
sun="8b3a43 d76138 fda735 ffda53 fffab0 be3a28 f98627 fff578"
amethyst="452364 7d43a6 b882e9 e7c2ff fff3ff ad385e f36a81 ffd283"
orchid="722550 b53683 ed5fb7 f69ec9 fff4de 814996 ed72b3 ffd9c9"
crystal="304663 537ea6 94d1cd ccfff2 fffff1 276590 3ec1d2 94ffef"
silver="474577 626eb4 869ee0 c3ddff f8fbff 454595 7b90de fffbb9"
bronze="523543 87503b be8247 eab86a fff8ac 1b655e 359f88 84ffe4"
void="261757 51258d 8235cc b96dff ffdfff 781765 e1378f ffbd59"
angel="443960 90728a d6bfa3 ffe8c4 fffffe b96649 f9be59 fffbae"
abyss="26204d 383264 47558d 8eb6d1 e5feff 156368 2dc497 96fff1"
nebula="322164 673aa5 9d6bec fba3ee fff4df 1b6193 31d7e6 a7fff7"
ember="601c3a a51943 e53548 ff6747 ffe19c a01a36 f94730 ffba52"
daffodil="674352 a75542 e49442 ffc668 fffff1 922747 e34854 ffdd8d"
group0=[silk,reed,ochre,river,rust,pearl,fern,daffodil,reed,lake,foam,coral,river,daffodil,lake,nebula,silver,abyss,orchid,amethyst,crystal,angel,sun,sun,silver,silver,bronze,fern,void,angel,nebula,ember,lake,orchid]
amber="813447 ad5034 dc8a44 fccd68 fff7b5 a73343 ff6840 fff79a"
honey="743c43 985b43 d49247 f4ca74 fff0b2 60353b b94a34 f78339"
pine="213243 3d5952 628669 a7be6d f2eb99 863739 d64c29 ffc640"
spruce="143546 1f565a 239975 6bcc74 f0ec95 584660 af5841 f3a451"
sand="704751 a67158 d99765 ebd6a1 fff2dc 644048 9e6557 f0b685"
slate="26364a 44566e 60859c 86aec1 e5ecdd 704146 a75541 d87c4d"
frost="323367 4463a7 6194d6 b4eeff f2ffff 4a55b6 6a9cf8 bffeff"
winter="213b58 345489 4c87b8 86b6d6 f6fdff 3c7895 79c6d6 bfefe3"
winterFire="1d2c54 325476 428ea8 b6ebe2 fbfed5 8d213e f84630 ffaa32"
dawn="653364 9c4984 d76f8e ffa39c fffdb3 953569 e0564a ffad4a"
copper="513246 813847 b44c45 f38860 ffdfa2 992a31 ed522d ffef97"
moon="333058 454583 7669a5 c0b9e8 f4f7ff 40336e 8469eb b3baff"
titan="463344 694366 97628a e7a48a fff7ba 754aa8 f47f65 ffc455"
twilight="3e245e 612b98 9072ce d089d9 ffe9f3 4887c4 76e1ed fffcea"
pulsar="362863 373eae 421eed 8a9bfe e6e6ff 3c57ce 35c8ff b6ffff"
mint="10414d 0e737a 24b6a8 7decbd ecffcf 5a479c a086eb ffbcc9"
opal="392b59 5e5183 957bae f6bae5 fff6fd 257397 40c8c0 f1ffc1"
garnet="590f36 9c1357 d02c55 ec5c6e fdeeb6 8a2045 f23342 ff9847"
sapphire="132754 233887 2d59c1 41abfb c1feff 244b99 37a2f5 ebfffe"
mist="403973 6961a0 9795d8 d2c5ea fff6fd 8a6ca8 ecabbc eadfff"
poppy="4e2354 93245d c73958 ff6163 ffee9a 4f2f75 d05488 ff8e81"
nova="391951 532359 96536a fa987d fff7e2 e74947 ff9c42 fffeaa"
rose="772056 9f3988 ef67b4 ffbbf4 fffdd0 b0356b ee4369 ffcd6c"
milky="323775 4670bd 71c3ec bbdffe f7ffe8 7558d4 d2a3ff fff3ff"
eclipse="21204a 40316f 61498e ad96ee e8efff a74379 fd844f ffee83"
gilt="603146 a75b45 d88443 ffe879 fffbb9 b26b42 f4cb59 fffff3"
sirius="29216d 4837a4 764ada a481ff f8f6ff 713da6 f174b6 ffefba"
comet="1c2764 2753cc 299bf2 51e2fc f3ffff 4b44a5 676bff ffcbd0"
# Редкие плавники сохраняют семейство оттенков. Узор на чешуе следует за биомом.
def trim(body,fins):return " ".join(body.split()[:5]+fins.split()[5:])
group1=[amber,honey,spruce,rust,slate,sand,river,pine,rust,spruce,amber,pine,slate,copper,silk,abyss,honey,pine,trim(orchid,amber),trim(amethyst,spruce),trim(crystal,honey),trim(angel,pine),trim(sun,copper),trim(sun,amber),trim(silver,bronze),trim(silver,amber),trim(bronze,fern),trim(fern,amber),trim(void,honey),trim(angel,spruce),trim(nebula,honey),trim(ember,honey),sapphire,trim(orchid,amber)]
group2=[crystal,winterFire,winter,trim(lake,orchid),slate,winterFire,winter,foam,slate,trim(copper,crystal),frost,trim(winter,crystal),winter,trim(foam,orchid),frost,crystal,winter,trim(abyss,winter),trim(amethyst,frost),trim(orchid,winter),trim(crystal,frost),trim(angel,crystal),trim(sun,winterFire),trim(sun,frost),trim(silver,crystal),trim(silver,sun),trim(bronze,winter),trim(fern,crystal),trim(void,frost),trim(angel,winter),trim(nebula,crystal),trim(ember,sun),comet,trim(orchid,frost)]
group3=[moon,twilight,pearl,trim(foam,moon),titan,silver,pulsar,titan,abyss,winterFire,moon,slate,pulsar,mint,twilight,abyss,titan,twilight,trim(amethyst,titan),trim(orchid,pulsar),trim(crystal,moon),trim(angel,twilight),trim(sun,titan),trim(sun,twilight),trim(silver,moon),trim(silver,pulsar),trim(bronze,pulsar),trim(fern,moon),trim(void,twilight),trim(angel,pulsar),trim(nebula,titan),trim(ember,moon),trim(comet,moon),trim(orchid,moon)]
group4=[poppy,mist,opal,garnet,trim(opal,garnet),mist,crystal,rose,twilight,ember,opal,trim(mint,crystal),opal,trim(foam,poppy),poppy,garnet,mist,trim(nebula,rose),trim(orchid,opal),trim(amethyst,rose),trim(crystal,poppy),trim(angel,garnet),trim(sun,rose),trim(sun,garnet),trim(silver,opal),trim(silver,poppy),trim(bronze,opal),trim(fern,garnet),trim(void,poppy),trim(angel,opal),trim(nebula,poppy),trim(ember,poppy),trim(comet,poppy),rose]
group5=[dawn,sirius,trim(eclipse,sirius),nova,dawn,comet,milky,nebula,eclipse,sirius,trim(eclipse,comet),pulsar,comet,trim(sun,sirius),gilt,abyss,trim(gilt,twilight),sirius,trim(amethyst,gilt),trim(orchid,milky),trim(crystal,sirius),trim(angel,gilt),trim(sun,gilt),trim(sun,milky),trim(silver,eclipse),trim(silver,gilt),trim(bronze,gilt),trim(fern,sirius),trim(void,nova),trim(angel,milky),trim(nebula,gilt),trim(ember,nova),trim(comet,gilt),trim(orchid,gilt)]
def fish(kind,swatch,variant=0):
    p=palette("#abcdnrstWK", "191c35 "+swatch+" fffff8 342343")
    im=sprite(48,32,p)
    def dot(key,*pts):
        for x,y in pts:
            im.putpixel((x,y),p[key])
    def line(key,*pts):stroke(im,p,key,pts)
    def poly(key,*pts):shape(im,p,key,pts)
    def mark(x,y,rows):brush(im,p,x,y,rows)
    def eye(x,y,small=False):
        if small:
            mark(x-1,y-1,"ntd W## t##")
        else:
            mark(x-2,y-2,".ntt. n###s tW##s t###r .srr.")
    def trunk(l=12,t=9,w=27,h=14,profile=0):
        """Профили тела от лососёвых до луны."""
        x=l+w
        y=t+h
        m=l+w//2
        k=t+h//2
        if profile==0:
            poly("a",(l,k-2),(m-3,t+1),(m,t),(x-7,t),(x-2,t+3),(x,k),(x-2,k+3),(x-9,y),(m-3,y-1),(l,k+2))
            poly("b",(l,k-1),(m-2,t+2),(x-7,t+1),(x-2,t+4),(x-1,k),(x-3,k+3),(x-8,y-1),(m-3,y-2),(l,k+1))
            poly("c",(l+1,k),(m-3,t+4),(x-6,t+3),(x-1,k),(x-4,k+2),(x-8,y-1),(m,y-1))
            poly("d",(l+2,k+1),(x-3,k+1),(x-3,k+3),(x-10,y),(m-4,y-2))
            poly("n",(m-3,y-2),(x-10,y-2),(x-3,k+2),(x-6,y-1),(x-9,y))
            line("d",(m-5,t+2),(m,t+1),(x-8,t+1))
        if profile==1:
            poly("a",(l,k-2),(m-5,t+2),(m,t),(x-8,t),(x-4,t+2),(x,k),(x-2,k+5),(x-9,y),(m-3,y-1),(l,k+2))
            poly("b",(l,k-1),(m-5,t+3),(m+2,t+1),(x-5,t+2),(x,k),(x-3,k+4),(x-8,y-1),(m-2,y-2),(l,k+1))
            poly("c",(l+1,k),(m-3,t+5),(x-5,t+4),(x-1,k),(x-3,k+5),(x-9,y-1),(m-4,y-2))
            poly("d",(l+1,k+1),(m+2,k),(x-1,k+2),(x-4,y-3),(x-10,y),(m-3,y-2))
            poly("n",(m-3,y-3),(x-8,y-3),(x-3,k+3),(x-5,y-2),(x-9,y))
            line("d",(m-5,t+3),(m,t+1),(x-9,t+1))
        if profile==2:
            poly("a",(l,k-2),(m-2,t),(x-9,t),(x-6,t+1),(x-4,k-1),(x,k-1),(x-1,k+2),(x-7,y),(m-3,y),(l,k+2))
            poly("b",(l,k-1),(m-1,t+1),(x-8,t+1),(x-3,k),(x-1,k),(x-7,y-1),(m-2,y-1),(l,k+1))
            poly("c",(l+1,k),(m,t+3),(x-8,t+3),(x-4,k+1),(x-7,y-1),(m,y-1))
            poly("d",(l+2,k+1),(x-4,k),(x-2,k+2),(x-7,y),(m-4,y-1))
            line("d",(m-6,t+2),(m-2,t+1),(x-9,t+1))
        line("b",(x-8,t+4),(x-9,k+1),(x-7,y-2))
        line("a",(x-3,k+1),(x-1,k+1))
        eye(x-5 if profile!=2 else x-7,k-2,w<20)
    def tail(x=14,y=15,mode=0):
        if mode==0:
            poly("r",(x-9,y-6),(x,y-1),(x+1,y+1),(x-9,y+6),(x-7,y))
            poly("s",(x-7,y-4),(x-1,y),(x-7,y+3),(x-5,y))
            line("t",(x-8,y-5),(x-4,y-3))
            line("t",(x-8,y+5),(x-1,y+1))
        elif mode==1:
            poly("r",(x-8,y-4),(x-4,y-4),(x,y-2),(x,y+2),(x-4,y+4),(x-8,y+4),(x-9,y))
            poly("s",(x-8,y-2),(x,y-1),(x-1,y+1),(x-8,y+3))
            line("t",(x-8,y-3),(x-2,y-3))
            line("r",(x-7,y+1),(x-2,y))
        else:
            poly("r",(x-10,y-9),(x-5,y-7),(x-3,y-5),(x+1,y),(x-6,y+6),(x-10,y+7),(x-6,y))
            line("s",(x-8,y-7),(x-2,y-2),(x-5,y+2),(x-9,y+6))
            line("t",(x-9,y-9),(x-6,y-7),(x,y))
    def fin(x,y,size=0):
        if size==0:mark(x,y,"...rrst .rssstb rsstbr rrr")
        elif size==1:mark(x,y,"......rrst ....rrsssr ..rsssttb .rsstbbr rstbb rr")
        else:mark(x,y,".rsst rssr")
    def crest(x,y):
        mark(x,y,".......rr .....rssr ...rsstsr .rssttrrr rssrrrrrb")
    def dots(points):
        for x,y in points:mark(x,y,".n s.")
    def ribbon(x,y,dy):
        line("s",(x,y),(x-6,y+dy),(x-11,y+dy),(x-15,y+dy*2))
        line("t",(x-3,y),(x-8,y+dy),(x-12,y+dy))
        dot("n",(x-16,y+dy*2))
    if kind==0: # Плотва
        poly("r",(7,11),(16,15),(16,17),(7,21),(9,16))
        line("s",(7,11),(9,14),(14,16),(7,20))
        line("t",(7,11),(10,13))
        poly("r",(18,13),(22,9),(26,8),(26,12))
        line("s",(20,11),(26,8))
        poly("r",(17,18),(16,22),(22,19))
        poly("s",(22,19),(21,23),(26,19))
        poly("b",(13,15),(21,12),(30,12),(36,15),(38,17),(36,19),(26,21),(19,19),(14,17))
        poly("c",(13,16),(22,14),(30,14),(36,16),(37,18),(28,20),(22,19))
        poly("d",(14,16),(24,16),(34,17),(36,18),(29,21),(21,19))
        poly("n",(20,18),(26,19),(36,18),(31,20),(26,20))
        line("a",(16,14),(21,12),(29,12))
        line("d",(21,13),(27,13))
        line("b",(29,13),(28,16),(30,19))
        dot("n",(19,16),(21,15),(23,16),(25,15),(27,16))
        mark(22,17,"..rsst rsssr")
        eye(33,15,True)
        line("a",(36,17),(38,17))
    elif kind==1: # Окунь
        poly("r",(6,10),(15,14),(15,17),(6,21),(7,15))
        poly("s",(6,11),(13,15),(8,15))
        line("t",(6,19),(11,17))
        poly("r",(18,12),(17,7),(20,9),(22,5),(23,8),(26,4),(27,6),(29,5),(31,10))
        poly("s",(19,9),(26,6),(28,6),(31,10),(22,12))
        line("r",(26,6),(27,10))
        line("t",(22,8),(25,7))
        poly("s",(17,17),(16,23),(23,20))
        poly("r",(21,21),(21,25),(27,22))
        poly("s",(26,20),(26,26),(31,21))
        poly("a",(13,14),(20,11),(23,9),(32,9),(36,12),(39,16),(37,20),(31,22),(23,22),(13,17))
        poly("b",(13,15),(21,12),(26,10),(32,10),(38,14),(37,18),(31,21),(21,20),(14,17))
        poly("c",(13,15),(22,14),(30,12),(38,15),(37,19),(32,22),(23,21),(13,16))
        poly("d",(16,17),(25,17),(35,16),(38,18),(32,22),(23,21))
        poly("n",(22,20),(31,20),(34,18),(37,19),(32,22),(26,22))
        for x,top,length in [(16,14,2),(19,13,4),(23,11,6),(27,10,5)]:
            poly("a",(x-1,top),(x+1,top-1),(x,top+length))
        line("d",(20,11),(24,10),(29,10))
        line("b",(30,13),(29,16),(31,20))
        mark(22,17,"....rrst rrrssstr rssssrr")
        dot("d",(21,15),(29,12),(25,14),(26,16),(18,16))
        dot("n",(19,18),(22,16),(25,17),(27,15),(32,17))
        eye(34,14)
        line("a",(36,17),(38,18))
    elif kind==2: # Карась
        poly("r",(7,9),(16,14),(16,16),(7,22),(9,15))
        poly("s",(8,12),(13,15),(8,18))
        line("t",(7,9),(10,12))
        poly("r",(16,13),(19,9),(19,6),(22,7),(27,5),(30,8),(29,12))
        line("s",(20,8),(27,6))
        poly("s",(17,18),(16,23),(23,21))
        poly("r",(24,21),(24,26),(29,23))
        poly("a",(13,15),(18,12),(24,8),(30,8),(35,11),(38,16),(37,20),(31,23),(23,23),(18,20),(13,17))
        poly("b",(13,15),(21,12),(25,9),(30,9),(35,12),(37,17),(34,21),(23,22),(14,17))
        poly("c",(15,16),(22,13),(27,10),(33,11),(37,15),(36,20),(30,23),(23,22))
        poly("d",(16,17),(25,15),(31,16),(37,18),(35,21),(32,22),(24,22))
        poly("n",(22,21),(34,20),(36,19),(34,22),(31,23),(27,23))
        line("d",(21,11),(25,9),(29,9))
        for x,y in [(19,14),(22,13),(25,12),(28,11),(21,16),(24,15),(27,14),(26,17)]:
            mark(x,y,".d cb")
        line("b",(31,13),(29,16),(31,20),(33,21))
        mark(23,17,"...rrst .rssstb rsstbr rrr")
        line("a",(36,18),(38,17))
        eye(34,14)
    elif kind==3: # Форель
        tail(12,16,1)
        crest(17,7)
        fin(18,19)
        trunk(12,11,29,11)
        line("s",(14,16),(24,15),(31,15))
        dots([(16,14),(21,13),(24,12),(27,14),(29,12),(19,16),(22,18),(26,16),(29,17)])
        fin(25,18)
    elif kind==4: # Лещ
        tail(15,16,2)
        crest(19,5)
        fin(18,21,1)
        trunk(14,8,24,17,1)
        for x,y in [(19,14),(22,12),(25,11),(28,11),(20,17),(23,15),(26,14),(22,19),(25,17),(28,17)]:
            mark(x,y,".d cb")
        fin(21,19,1)
    elif kind==5: # Сом
        tail(13,16,1)
        poly("r",(20,18),(10,22),(25,24),(30,22))
        crest(19,6)
        trunk(12,10,26,12)
        fin(21,18)
        eye(33,14,True)
        line("d",(37,17),(42,17),(44,20),(46,21))
        line("c",(35,19),(40,21),(41,24))
        line("s",(36,16),(40,14),(45,14))
        line("a",(16,16),(22,16),(27,15),(31,13))
        dots([(19,14),(22,13),(25,12),(29,12)])
    elif kind==6: # Щука
        tail(13,16)
        crest(12,7)
        fin(12,19)
        trunk(12,11,32,10,2)
        line("a",(36,17),(42,17))
        dot("n",(39,18),(41,18))
        fin(28,18)
        for x in (16,20,24,28,32):line("a",(x,13),(x+1,15),(x,16))
        dots([(18,15),(22,14),(26,15),(30,14)])
    elif kind==7: # Карп
        tail(14,16,2)
        poly("r",(16,12),(18,8),(24,8),(28,6),(31,10))
        line("s",(19,9),(28,7))
        fin(16,21)
        trunk(14,9,25,15,1)
        line("r",(37,18),(40,20),(40,23))
        line("r",(36,19),(38,21),(37,23))
        for x,y in [(18,15),(21,13),(24,12),(27,11),(20,17),(23,15),(26,14),(22,19),(25,17),(28,16)]:
            mark(x,y,".n cba")
        fin(22,18,1)
    elif kind==8: # Вьюн
        tail(13,18,1)
        crest(18,8)
        trunk(11,12,30,9)
        line("a",(12,18),(22,16),(29,16))
        line("n",(14,19),(22,17),(28,17))
        for x in range(15,31,3):dot("a",(x,14))
        line("t",(39,17),(41,19),(41,22))
        line("d",(38,17),(39,20),(38,23))
        fin(26,18,2)
    elif kind==9: # Голец
        tail(13,16,2)
        crest(17,6)
        fin(17,20)
        trunk(12,10,30,12)
        poly("s",(16,17),(26,18),(34,17),(32,21),(25,21))
        dots([(15,15),(19,13),(23,12),(25,14),(28,13),(31,12),(18,16),(22,15),(28,16)])
        fin(24,18,1)
    elif kind==10: # Дискус
        tail(16,16,1)
        poly("r",(14,15),(18,7),(27,4),(32,7),(24,15),(34,23),(26,28),(18,25))
        line("s",(18,8),(26,5),(30,6))
        line("s",(19,24),(27,27),(31,24))
        trunk(15,7,21,18,1)
        for x,y in [(19,11),(23,9),(27,9)]:
            line("a",(x,y),(x-2,16),(x+1,22))
            line("t",(x+1,y),(x-1,16),(x+2,21))
        fin(23,18)
        dot("n",(26,14),(22,16),(28,12),(32,17))
    elif kind==11: # Крылатка
        tail(14,16,2)
        for x,y in [(13,7),(17,4),(21,2),(25,2),(29,4)]:
            poly("r",(x,y),(x+5,9),(x+6,13),(x+2,14))
            line("t",(x,y),(x+4,10))
            poly("s",(x+4,17),(x-2,29-y//2),(x+4,23),(x+6,19))
            line("n",(x+4,19),(x,28-y//2))
        trunk(13,10,26,13)
        for x in (17,21,25,29):line("r",(x,12),(x-2,15),(x,20))
        fin(20,18,1)
        ribbon(35,12,-4)
    elif kind==12: # Осётр
        tail(13,17,2)
        crest(14,8)
        fin(14,19)
        trunk(12,12,32,10,2)
        for x,y in [(15,13),(19,12),(23,11),(27,11),(31,11)]:
            mark(x,y,".n dnna")
            mark(x+1,y+4,".d ncd")
        line("t",(39,18),(39,22))
        line("n",(37,19),(37,23))
        fin(25,18,1)
    elif kind==13: # Фугу
        tail(15,16,1)
        for x,y in [(14,9),(18,6),(23,4),(28,4),(32,6),(36,9)]:
            poly("s",(x,y),(x+1,13),(x+4,13))
            poly("t",(x,32-y),(x+1,18),(x+3,18))
        trunk(14,7,23,18,1)
        for x,y in [(17,13),(19,17),(22,12),(23,16),(25,10),(28,13),(29,16),(31,10),(32,19),(25,20),(27,22)]:
            mark(x,y,"a# ba")
        fin(18,18)
        mark(35,16,".sst rsst .rr")
    elif kind==14: # Парусник
        tail(12,18,2)
        poly("r",(11,17),(15,12),(18,7),(22,4),(29,4),(32,7),(31,14))
        poly("s",(16,13),(20,7),(28,5),(30,7),(29,15))
        for x in (19,22,25,28):line("r",(x,7),(x-1,14))
        line("t",(17,9),(22,5),(28,5))
        trunk(12,13,26,10)
        poly("b",(35,16),(46,13),(37,18))
        line("d",(37,16),(46,13))
        fin(23,19,1)
        dots([(17,16),(20,15),(23,15),(26,15),(29,15)])
    elif kind==15: # Скат
        line("t",(2,15),(8,18),(16,16))
        poly("a",(10,17),(21,11),(22,4),(20,2),(31,7),(37,15),(40,17),(35,21),(29,28),(23,29),(24,23),(17,19))
        poly("b",(13,17),(23,12),(24,5),(30,8),(36,15),(34,20),(29,26),(24,28),(25,21))
        poly("c",(18,16),(28,12),(36,14),(39,17),(35,20),(27,23),(26,20))
        poly("d",(16,18),(31,17),(40,17),(32,21),(26,20))
        line("s",(22,3),(30,7),(35,14))
        line("t",(24,28),(29,26),(33,22))
        dots([(24,9),(26,12),(27,8),(30,11),(20,15),(23,16),(26,15),(29,21),(28,24),(32,21)])
        eye(33,15,True)
        mark(36,16,"cdaa .dna")
    elif kind==16: # Рыба-луна
        poly("a",(19,11),(15,1),(24,5),(29,11),(26,21),(22,26),(15,30),(19,20))
        line("s",(17,2),(22,6),(26,11))
        line("d",(18,28),(24,23))
        tail(18,16,1)
        trunk(16,7,21,17,1)
        poly("b",(16,12),(20,9),(19,17),(21,22),(16,20))
        for x,y in [(19,13),(21,16),(24,10),(25,13),(28,11),(29,19),(31,21)]:
            mark(x,y,"nd da")
        fin(22,17)
    elif kind==17: # Мурена
        poly("r",(4,20),(14,18),(19,22),(24,19),(25,11),(28,6),(34,5),(37,10),(29,20),(25,25),(19,28),(12,23))
        poly("a",(3,19),(14,21),(20,24),(23,20),(27,11),(31,8),(36,8),(40,10),(43,13),(36,15),(41,18),(33,17),(29,21),(24,26),(19,27),(12,23))
        poly("c",(9,21),(19,25),(25,20),(28,12),(33,9),(39,11),(40,13),(34,14),(38,17),(32,16),(27,23),(21,26))
        line("d",(21,26),(27,21),(29,17),(34,15),(39,17))
        line("s",(13,21),(17,23),(22,22),(25,16),(27,10),(32,7))
        eye(36,11,True)
        dots([(14,22),(18,24),(23,22),(26,19),(28,16),(29,12),(32,10)])
        dot("n",(38,14),(40,14),(38,16))
    elif kind==18: # Меч
        tail(12,16,2)
        poly("r",(17,13),(19,5),(21,4),(25,12))
        line("t",(20,5),(23,11))
        trunk(11,11,24,10)
        poly("c",(32,15),(46,12),(34,16))
        line("n",(34,14),(46,12))
        line("t",(12,16),(19,14),(25,14))
        fin(17,18,1)
        ribbon(24,18,3)
    elif kind in (19,22): # Вуалехвост, золотая
        poly("r",(19,15),(14,9),(8,7),(3,3),(4,10),(10,15),(2,23),(3,27),(10,25),(18,19))
        poly("s",(18,16),(10,11),(4,7),(6,11),(12,16),(7,20),(4,26),(12,22))
        line("t",(4,8),(10,13),(17,15),(9,20),(6,24))
        line("n",(5,24),(12,18),(15,17))
        crest(20,6)
        fin(17,21,1)
        trunk(17,9,23,14,1)
        if kind==19:
            ribbon(27,11,-4)
            ribbon(23,18,4)
            line("t",(18,15),(24,12),(29,12))
            line("s",(20,17),(25,14),(29,15))
        else:
            for x,y in [(19,15),(22,13),(25,12),(28,11),(21,17),(24,15),(27,14),(30,13),(26,17),(29,16)]:
                mark(x,y,".n sra")
            poly("s",(27,10),(25,4),(34,8),(36,11))
            line("t",(26,5),(33,8))
        fin(23,19,1)
        dot("n",(12,10),(14,23),(16,19),(8,22),(8,11))
    elif kind==20: # Бабочка
        tail(13,16,1)
        for sign in (-1,1):
            poly("r",(16,16),(12,16+sign*11),(17,16+sign*14),(24,16+sign*11),(32,16+sign*5))
            poly("s",(18,16),(14,16+sign*10),(17,16+sign*12),(22,16+sign*10),(29,16+sign*4))
            line("t",(16,16+sign*11),(19,16+sign*8),(24,16+sign*6))
            mark(15,15+sign*8,".n. d#d .d.")
        trunk(13,11,26,10)
        line("r",(21,12),(23,16),(21,19))
        line("t",(24,12),(27,16),(24,20))
        fin(24,17)
        line("s",(35,11),(39,7),(42,7))
        dot("n",(43,7))
    elif kind==21: # Корона
        tail(14,17,2)
        poly("r",(18,13),(16,5),(22,8),(25,2),(28,8),(34,5),(32,12))
        line("t",(17,6),(22,10),(25,4),(28,10),(33,6))
        for x,y in [(16,5),(25,2),(34,5)]:mark(x-1,y-1,".n. ntn .s.")
        fin(18,21)
        trunk(13,11,27,13,1)
        line("t",(19,14),(23,12),(28,12))
        for x in (19,23,27):mark(x,15,".n. ntn .s.")
        fin(22,20,1)
    elif kind==23: # Перистая
        tail(14,16,2)
        for x,y in [(15,5),(20,2),(25,2),(30,4),(35,7)]:
            for sign in (-1,1):
                poly("r",(x,16+sign*(16-y)),(x+2,16+sign*(14-y)),(x+1,16+sign*4),(x-2,16+sign*3))
                line("t",(x,16+sign*(16-y)),(x,16+sign*5))
                dot("n",(x,16+sign*(15-y)))
        trunk(13,10,26,12)
        ribbon(28,16,3)
        fin(22,18,1)
        dots([(17,15),(21,13),(25,12),(29,12),(21,16),(25,15),(28,16)])
    elif kind==24: # Полумесяц
        poly("a",(15,3),(26,2),(34,5),(38,10),(38,19),(34,25),(25,29),(15,28),(22,24),(26,19),(26,13),(23,8))
        poly("b",(18,3),(26,3),(33,6),(37,10),(37,19),(32,25),(24,28),(18,28),(25,24),(28,19),(27,12),(24,7))
        poly("d",(21,4),(27,4),(32,7),(36,11),(34,21),(29,25),(24,26),(30,21),(30,10))
        line("n",(18,3),(26,4),(32,7),(35,10))
        line("s",(19,28),(25,24),(28,20),(28,12),(24,7))
        ribbon(24,8,2)
        ribbon(27,21,-1)
        eye(34,13)
        fin(24,17,1)
        dot("n",(31,9),(29,7),(32,18),(34,19),(30,22))
        line("a",(36,17),(38,16))
    elif kind==25: # Удильщик
        tail(14,17,1)
        crest(15,8)
        trunk(13,11,24,14,1)
        line("s",(26,12),(29,6),(33,4),(38,4),(41,7),(41,10))
        line("d",(29,7),(33,5),(37,5))
        mark(38,9,"..ttt. .tnnnt tnnWWt tnWWnt .tnnt. ..ss..")
        poly("#",(29,19),(36,17),(37,22),(32,23))
        for x in (30,32,34,36):line("n",(x,19),(x+1,20))
        dot("n",(32,22),(34,22),(36,21))
        fin(18,19,1)
        dots([(18,15),(21,13),(26,14),(23,16),(26,17)])
        eye(32,15)
    elif kind==26: # Латимерия
        tail(14,16,1)
        mark(2,14,".rsst rsssr .rrr")
        crest(15,7)
        crest(23,5)
        fin(15,21,1)
        fin(25,21,1)
        trunk(14,9,27,14,1)
        for x,y in [(17,14),(20,12),(23,11),(26,11),(29,11),(19,16),(22,14),(25,13),(28,14),(21,18),(24,17),(27,16),(30,16)]:
            mark(x,y,"nb ba")
        fin(23,18,1)
    elif kind==27: # Наутилус
        mark(8,5,"""
        ........aaaaaaa
        ......aabbbcccca
        ....aabbccddnnndaa
        ...abbccdddcccccdda
        ..abcdnnccaabbbbcdda
        .abcdnncaabbccccbbbca
        .abcddcabccdddnndcbaa
        abccddabccddcccdndcbaa
        abcddbabcdccaabcddcbaaa
        abcdcbabccabccabcddbaaa
        abcdcbabccabndabcddbaaa
        abcdcbabccabbbaccdcbaaa
        abcdcbabbccaaabcddcbaaa
        .abccbbabbcccdnddcbaaa
        .abcccbbaabbcccbbbaaa
        ..abbcccbbaaaaabbbaa
        ...abbcccccbbbbccba
        ....aabbccccccccba
        ......aabbbbbbaa
        .........aaaaa""")
        for x,y in [(10,12),(13,9),(17,7),(22,6),(26,7),(9,18),(12,21),(16,23),(22,23)]:
            line("s",(x,y),(x+1,y+2))
        poly("b",(23,22),(30,15),(35,15),(39,21),(31,25))
        poly("c",(26,22),(30,17),(35,17),(36,21),(31,24))
        eye(33,18)
        for x,y in [(43,14),(45,19),(43,23),(41,27)]:
            line("s",(33,22),(x-4,y),(x,y))
            dot("n",(x,y-1))
    elif kind==28: # Дракон
        tail(13,19,2)
        for x,y in [(12,9),(17,7),(22,5),(27,3),(32,3)]:
            poly("r",(x,y),(x+8,y+7),(x+5,y+11),(x+1,y+7))
            line("t",(x,y),(x+4,y+5))
        trunk(12,10,32,14,2)
        line("a",(37,18),(43,18))
        dot("n",(39,19),(41,19))
        for x,y in [(15,16),(18,15),(21,14),(24,13),(27,12),(30,11),(18,18),(21,17),(24,16),(27,15),(30,14)]:
            mark(x,y,"nt sr")
        fin(21,19,1)
        ribbon(40,18,4)
        ribbon(42,19,2)
        line("t",(34,10),(31,6),(33,3))
        line("d",(36,11),(33,7),(35,4))
    elif kind==29: # Кит
        poly("a",(17,19),(11,19),(8,10),(5,9),(2,3),(9,5),(11,8),(14,5),(19,6),(13,10),(13,14),(20,16))
        poly("c",(16,18),(12,18),(9,10),(4,6),(8,7),(11,9),(15,6),(12,10),(12,15))
        line("n",(3,4),(8,6),(11,9),(15,6))
        poly("a",(12,16),(21,11),(29,8),(37,8),(42,11),(44,16),(43,21),(38,24),(29,25),(20,23),(13,20))
        poly("b",(14,16),(24,11),(31,9),(37,9),(41,12),(43,17),(41,21),(32,24),(19,21))
        poly("c",(13,18),(25,14),(37,13),(43,17),(42,20),(37,23),(26,22))
        poly("d",(16,20),(29,19),(39,19),(43,17),(42,21),(36,24),(26,23))
        line("n",(22,12),(30,9),(36,9))
        line("a",(33,18),(39,19),(43,17))
        poly("a",(23,17),(31,18),(26,26),(19,28))
        line("s",(21,27),(27,20),(29,19))
        eye(32,16,True)
        dots([(17,16),(21,14),(25,13),(28,11),(31,13),(35,11),(39,13),(27,16)])
        mark(28,3,"t..d. .n.n. ..n.. ...c. ...d.")
    elif kind==30: # Небесный змей
        tail(12,12,2)
        for x,y in [(13,12),(17,15),(21,16),(25,13),(29,9),(33,7)]:
            poly("r",(x-1,y-5),(x+6,y),(x+2,y+5),(x,y))
            line("t",(x,y-4),(x+2,y))
        path=[(11,12),(16,17),(21,21),(25,19),(29,13),(34,10),(40,11)]
        for col,w,dy in [("a",8,0),("b",6,0),("c",4,1),("d",2,3)]:
            stroke(im,p,col,[(x,y+dy) for x,y in path],w)
        poly("c",(34,7),(40,8),(45,12),(43,15),(37,15),(34,13))
        eye(39,10)
        line("a",(41,13),(44,13))
        fin(18,23,1)
        fin(27,16,1)
        ribbon(43,14,5)
        ribbon(42,15,3)
        line("t",(36,7),(32,4),(33,1))
        dots([(13,12),(16,15),(19,18),(22,19),(25,17),(28,14),(31,10),(34,8)])
    elif kind==31: # Красная луна
        tail(14,16,2)
        poly("r",(12,14),(15,4),(20,10),(25,3),(29,10),(33,4),(35,12))
        line("t",(14,13),(16,7),(19,11),(25,5),(29,11),(33,6),(33,10))
        fin(15,20,1)
        trunk(13,10,28,13,1)
        for x in (18,23,28):mark(x,13,"..t. .ts. .sr. sr.. r...")
        fin(23,18,1)
        line("n",(37,11),(39,7),(38,3))
        ribbon(32,22,3)
    elif kind==32: # Звёздный дождь
        for x,y in [(5,7),(2,11),(7,14),(2,19),(7,23),(4,26)]:
            line("s",(x,y),(14,y),(22,16))
            line("t",(10,y),(21,16))
            dot("n",(x+1,y))
        tail(21,16,2)
        crest(23,7)
        trunk(20,10,22,13)
        for x,y in [(14,14),(17,11),(24,14),(30,12),(20,19)]:
            mark(x,y,".n. nWn .n.")
        fin(24,18,1)
    elif kind==33: # Цветение
        tail(15,16,2)
        for x,y in [(12,8),(16,6),(21,4),(26,3),(31,6)]:
            for sign in (-1,1):
                poly("r",(x+4,16),(x,16+sign*(14-y)),(x+1,16+sign*(16-y)),(x+4,16+sign*(16-y)),(x+6,16+sign*(13-y)),(x+5,16))
                line("s",(x+2,16+sign*(15-y)),(x+3,16+sign*(12-y)),(x+4,16))
                dot("t",(x+2,16+sign*(16-y)))
        trunk(14,10,26,12)
        mark(21,12,".ts..st .ssrrss. ..rttsr srrtntrrs tsrstsrrt ..srrs. .st..ts.")
        fin(26,18)
        dot("n",(19,14),(31,12),(29,17))
    if variant:
        alternates=variant>5
        v=variant if not alternates else variant-5
        # The anchors sit on the back of each species. Ribbons and fins drift to the left.
        ax,ay=[(25,11),(24,9),(24,9),(25,11),(24,10),(24,10),(24,11),(25,10),
               (25,12),(25,10),(24,8),(25,10),(25,12),(24,9),(25,13),(26,10),
               (25,9),(30,10),(23,11),(26,10),(25,11),(26,11),(27,10),(25,10),
               (31,8),(24,12),(25,10),(20,9),(26,11),(28,10),(31,10),(26,11),(28,11),(25,11)][kind]
        if v==1:
            if kind in (0,3,6,7,9,10,14,18,19,22,25,26,28,30,32):
                ribbon(ax,ay,-2)
            if kind in (1,2,4,5,8,11,12,13,16,20,23,24,27,29,33):
                mark(ax-5,ay-4,"...r. ..rsr .rstss sstrrsr rrraa")
            if kind in (2,3,5,6,8,9,10,12,14,15,16,18,22,25,26,29):
                for x,y in [(ax-5,ay+4),(ax-1,ay+3),(ax+3,ay+2)]:
                    mark(x,y,".n sra")
            if kind in (0,1,4,7,11,13,17,19,20,21,23,24,27,28,30,31,32,33):
                mark(ax-3,ay+2,".tss. tnnbt sanas .rsr.")
            if kind==6:
                poly("d",(39,15),(46,14),(39,16))
            if kind==21:
                for x in (16,26,33):mark(x-3,2,"n....n .s..s. .rsr.. ..r...")
            if kind==29:mark(22,4,"..t..n. .st..s. .btsrs.t .rsrsras rbbbbaaab")
        elif v==2:
            if kind in (0,1,3,5,6,8,9,12,14,17,18,19,22,24,25,27,29,32):
                poly("s",(ax-6,ay),(ax-8,ay-4),(ax-5,ay-2),(ax-3,ay-5),(ax-2,ay),(ax,ay-3),(ax+1,ay+1))
                line("n",(ax-7,ay-3),(ax-4,ay),(ax-3,ay-4))
            if kind in (2,4,7,10,11,13,15,16,20,21,23,26,28,30,31,33):
                mark(ax-4,ay-3,"..n.. .nnd. .tdd. dnddb .sa..")
                ribbon(ax+3,ay+10,2)
            if kind in (0,2,3,4,6,7,8,9,10,12,14,16,18,20,21,23,25,26,28,31,32,33):
                line("t",(ax-8,ay+6),(ax-4,ay+4),(ax-2,ay+5),(ax+2,ay+3))
                dot("n",(ax-5,ay+3),(ax-3,ay+4),(ax,ay+3))
            if kind in (1,5,11,13,15,17,19,22,24,27,29,30):
                mark(ax-2,ay+2,"..n.. .nta. ttWnn .ntd. ..d..")
            if kind==9:mark(34,17,".stt. ssrr.")
            if kind==15:
                line("n",(22,12),(27,16),(20,18),(26,21),(23,27))
            if kind==25:mark(39,10,".tt. tWWt tWnt .tt.")
        elif v==3:
            if kind in (1,2,3,4,6,8,9,11,12,13,14,16,18,20,21,23,24,26,29,31,32,33):
                mark(ax-9,ay+2,"...sttt. .tt..... s...ana. .t..nbb. ..tttss")
                line("n",(ax-5,ay+3),(ax-2,ay+2),(ax+2,ay-1))
            if kind in (0,5,7,10,15,17,19,22,25,27,28,30):
                mark(ax-4,ay+2,"..nnn .trr.. stba.. srtan. .trs. ..nsn.")
            if kind not in (1,11,14,17,20,21,23,28,30,31,33):
                mark(ax-5,ay-7,"..ss. .ndbs .dba. .ss.. ..s.. .r... r....")
                dot("n",(ax-7,ay-5),(ax,ay-4))
            if kind==12:
                poly("s",(12,14),(1,16),(12,19))
                line("n",(4,16),(13,16))
            if kind in (15,18,19,22,25,28,30):
                ribbon(ax+2,ay+7,3)
            if kind==29:mark(34,3,".tt. tndt sdtb .ss.")
        elif v==4:
            if kind in (0,3,5,7,9,11,12,13,14,15,17,19,21,23,25,27,28,29,31,33):
                mark(ax-6,ay+2,".st..ts. ssrrrsss .srntrs. .rrtnrs. ssrsssrr .ts..st.")
                mark(ax,ay-5,".t. sns stt .s. .r.")
                dot("n",(ax-8,ay+3),(ax-5,ay+1),(ax+1,ay+3))
            else:
                mark(ax-6,ay+1,"....n. ..ndts. .ndtssr ntsrraa .tsaab. ..sba. ...r.")
                mark(ax-5,ay-6,"..n. .ncd .dc. tcad sb.a rs.r")
            if kind in (0,2,3,4,6,7,8,10,11,15,18,19,21,22,24,25,26,27,29,30,32):
                ribbon(ax,ay,-3)
            if kind in (5,13,16,29):
                mark(33,3,".nn. d..c c..b .cb.")
            if kind==28:mark(37,3,".sts. rrnrs .srs.")
        elif v==5:
            if kind in (0,1,3,4,5,7,8,9,10,12,13,16,18,19,20,22,25,26,29,32):
                ribbon(ax-4,ay,-3)
                ribbon(ax-3,ay+6,3)
            if kind in (1,4,5,7,9,10,13,15,16,19,20,23,24,25,26,27,28,29):
                mark(ax-7,ay+1,"..sstnn. .str..rn t.r.tt.r s.tnnn.s s.bst..s .st...t. ..tsst.")
            else:
                line("s",(ax-10,ay+5),(ax-6,ay+3),(ax-2,ay+5),(ax+2,ay+2))
                for x,y in [(ax-10,ay+5),(ax-6,ay+3),(ax-2,ay+5),(ax+2,ay+2)]:
                    mark(x-1,y-1,".t. nWn .t.")
            if kind not in (1,11,14,15,16,20,21,23,28,30,31,33):
                mark(ax-2,ay-6,"..t. n.t. .nWt s.nt .sr. .r..")
            if kind in (1,11,14,15,16,20,21,23,28,30,31,33):
                for x,y in [(14,5),(21,3),(29,4)]:
                    mark(x-1,y-1,".n. tWt .s.")
            if kind==5:mark(41,15,".n. nWn .n.")
            if kind==6:line("n",(2,14),(17,16))
            if kind==30:
                line("n",(9,23),(17,19),(23,16),(28,23),(33,21),(35,18),(31,16),(17,24),(12,24),(9,20))
        if alternates:
            if kind==31:
                if v==1:mark(13,1,".s...t rts.ts. .rrrr. ..srr. ...r..")
                if v==2:mark(28,2,"..nt. .ndct dttbb .trb. ..r.")
                if v==3:mark(31,4,"...nttss. .nt....ss tttssstt. ..trr.")
                if v==4:mark(18,4,".n. .ts...n sts..ns sar.ntr .rrttr. ..rrr.")
                ribbon(31,18,3)
            elif kind==32:
                line("t",(1,16),(8,17),(14,16),(24,16))
                for x,y in [(6,18),(11,12),(13,21),(18,8)]:
                    mark(x-1,y-1,".d. dnd .d.")
            elif kind==33:
                ribbon(25,16,-3)
                ribbon(25,16,3)
                mark(16,12,".d..d. tdrsdt .tnnt. .srrs. tt..ss")
    # Continuous one-pixel silhouette.
    mask=im.getchannel("A")
    out=sprite(48,32,p)
    for dx,dy in [(0,1),(1,0),(0,-1),(-1,0)]:
        out.paste(p["#"],(dx,dy,48+dx,32+dy),mask)
    out.alpha_composite(im)
    return out

if __name__=="__main__":
    frames=[]
    extra=[
        None,[trim(ember,spruce),trim(comet,spruce),trim(pine,sun)],
        [trim(ember,crystal),trim(comet,crystal),trim(frost,orchid)],
        [trim(ember,titan),trim(comet,titan),trim(mist,twilight)],
        [trim(ember,opal),trim(comet,opal),trim(crystal,rose)],None
    ]
    for row,group in enumerate([group0,group1,group2,group3,group4,group5]):
        assert len(group)==34
        frames.extend(fish(i,c,row) for i,c in enumerate(group))
        if extra[row]:
            frames.extend(fish(i+31,c,row+5) for i,c in enumerate(extra[row]))
        else:
            frames.extend([sprite(48,32,{})]*3)
    species=[f for f in frames if f.getbbox()]
    assert len(species)==len({f.tobytes() for f in species})==216
    sheet("fish",frames,37)
