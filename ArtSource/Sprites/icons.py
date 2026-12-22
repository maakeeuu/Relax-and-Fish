"""Инвентарь. Пиксельные рисунки на сетке 24 на 24."""
from pixels import *
ink=palette("#bBareoywfskdgGTtxAVC","231e38 54263a 874339 c36c38 f4a33f ffc957 ffe786 fff8b8 fffae5 fcae97 ec5b48 b92f49 323e64 696690 a9c0cc dcf3ea 215366 339085 6bc89e 404692 b68fed")
def icon(n):
    im=sprite(24,24,ink)
    def stamp(x,y,d):brush(im,ink,x,y,d)
    def line(key,*pts):stroke(im,ink,key,pts)
    def poly(key,*pts):shape(im,ink,key,pts)
    if n==0:
        stamp(3,3,"""
        ......######
        ....##oyooya##
        ...#owwyyyeeoa#
        ..#owyreerrreea#
        .#owyreoyyorrea#
        .#wyreooyrreeraB#
        #oyreoooyreoeerB#
        #eyreooyyrroeerB#
        #eyreoyyyrroeerB#
        #eyreeyyrrrooera#
        #eeareoarrrooera#
        #reeaorrrroeerea#
        .#eeareeeeeeryra#
        .#reeaarrrreyea#
        ..#aeeooyyyeeaB#
        ...#aaeeeeeaaB#
        ....##aaaaBB##
        ......######
        """)
    elif n==1:
        stamp(2,2,"""
        .............#######
        ..........###TTTTxt#
        ........##wwTTTxxtt#
        .......#wTTTTxxtttA#
        ......#wTTxxxxxttAA#
        .....#TTxxxxxtttA#A#
        .....#TxxxxxtttAxxt#
        ....#wxxxxxtttAxxtt#
        ....#TxxxxtttAxxttA#
        ....#TtxxtttAxxttA#
        ...#TttxtttAttttAA#
        ...#xtttttAtAAAA##
        ...#AttttAttttA##
        ...#AtttAttAAA#
        ...#AttAtAA###
        ....#tyAA##
        ...#woa##
        ..#yoa#
        .#yoa#
        ..##
        """)
    elif n==2:
        stamp(1,4,"""
        ................####
        .............###oyoa#
        ..........###oywwkooa#
        .......###oywwoekoeyo#
        ....###oywwyyorkeyya#
        .###oywwyyeeeooyyeo#
        #oywwyokeoewwooyyeoa#
        #yoyoeykoowyyorooyea#
        .#aoyyekoyyyeooyya##
        ..#oeeokooeeooyoa#
        .#oyyyekeyooyya##
        .#ayyyokoooaa##
        ..#aooeoa##
        ..#aeaa##
        ...###
        """)
        stamp(11,8,"..kk. .koyk kkyrk bkkk. .b..b")
    elif n==15:
        stamp(4,0,"""
        ........#####
        .......#wwwTG#
        .......#w###G#
        .......#T###T#
        ........#GTG#
        ........#kkk#
        .......#fsfks#
        .......#sffks#
        .......#kkkkk#
        ........#TwG#
        ........#TwG#
        ........#TwG#
        .#......#TwG#
        #w#.....#TwG#
        #ww#....#TwG#
        #wTT#...#TwG#
        #wG##...#TwG#
        #TG#....#TwG#
        #TG#...#wwGG#
        .#TG###wwTG#
        .#TTTTwwTG#
        ..#GTTTTG#
        ...#gGGg#
        ....####
        """)
    elif n==20:
        stamp(1,1,"""
        ..........##..........
        .........#yo#.........
        ...##....#oo#....##...
        ..#yo#....##....#yo#..
        ...#oo#..####..#oo#...
        ....##.##wyyyaa.##....
        ......#wwyyooee#......
        .....#wwyooooeee#.....
        .....#wyoooooeer#.....
        .##.#wyoowwooeeer#.##.
        #yo##yooowoooeeea##yo#
        #oo##yooooooeeeea##oo#
        .##.#ooooooeeeera#.##.
        .....#ooooeeeeea#.....
        .....#eoeeeeeera#.....
        ......#reerrraa#......
        ....##.##aaaa##.##....
        ...#yo#..####..#yo#...
        ..#oo#....##....#oo#..
        ...##....#yo#....##...
        .........#oo#.........
        ..........##..........
        """)
    elif n in (21,22):
        moon=palette("#eoyw","25213a 7287b8 a8cde0 dcf3ee fffae5" if n==21 else "29192e 9d203a db3941 f56945 ffb962")
        brush(im,moon,2,2,"""
        ........#####
        ......##wyye#
        ....##wwyye#
        ...#wwyyee#
        ..#wwyyoo#.....##
        ..#wyyoee#....#ww#
        .#wwyyoe#......##
        .#wyyoee#...#
        #wwyyoee#..#y#
        #wyyyoee#...#
        #wyooyooe#
        #wyyooooe#........#
        .#wyyyooye#......#e#
        .#wyyooyyoe##..##oe#
        ..#wyyooyyyyoeeooe#
        ..#wwyyooooyyyooee#
        ...#wwyyyoooyyoee#
        ....##wwyyooyee##
        ......##yyooe##
        ........#####
        """)
    elif n in (3,4):
        scroll=palette("#bBreoyw","252139 66343e 9d533a c1784a f6b856 ffda81 fff3bf fffff7" if n==3 else "252139 532650 8d438c 8962be c387dd ebb1e5 fde9c8 ffffed")
        brush(im,scroll,3,2,"""
        ............####
        ..........##ywww#
        ........##ywyreo#
        ......##yywwreoo##
        ....##ywwyyyoeorbr#
        ..##ywwyyooooyrrbr#
        .#wywyyooBeeoobrr#
        #wyoyooBrreeroob#
        #yrbyBbreeeeoob#
        .#BBboeeorooeob#
        ..#Bboyooroeeob#
        ...#eeoyBrroooob#
        ...#eyeeroooyyeo#
        ...#eeyoooywwyyeo#
        ...#eeoywyyrbrroe#
        ..#ryywyyr#bboor#
        ..#oyybr##.#####
        ..#robob#
        ...#bbr#
        ....###""")
        stamp(8,10,"""
        .#ksk#
        #kfsyk#
        #skokk#
        .#kkk#
        .k##k
        #b..b#""")
    elif n in (5,6):
        rock=palette("#bBGgdtw","28203d 2d386a 354d84 4d72ac 6a9cdb a3eaeb c8fff2 fffff4" if n==5 else "2c193d 472157 633489 9d52b4 d578ca f7b8d5 fff6b5 fffff9")
        brush(im,rock,3,3,"""
        .......#####
        .....##tttdd##
        ....#wttddgggG#
        ...#tddggwgggGB#
        ..#tddggtttggGBB#
        ..#dgggtGGdtgGBB#
        .#tgggtGdtGdtGBBb#
        .#dggtGdddtGdGBBb#
        #dggtGdtwtdtGGBBb#
        #dggGtGdtdtGGGBBb#
        #dgGGGtGdtGGGBBb#
        #gGGGGBttGBBBbbb#
        .#GGBBBBBBBbbb##
        .#BBBBBbbbbb##
        ..##bbbbbb##
        ....######""")
        if n==6:
            stamp(15,1,"..y.. ..w.. ywwwy ..w.. ..y..")
            stamp(2,15,".w. ywy .w.")
    elif 7<=n<=11 or 28<=n<=30:
        vial=n-7 if n<12 else n-23
        dye=palette("#bGroysfdw","25203c 443153 715074 9b624e eeb968 f9edbe "+[
            "268068 45d492 98f2bd",
            "863a4a e04d57 ff9973",
            "693444 a55942 e2a95b",
            "a15d37 e19030 ffe162",
            "743998 b864d1 ffaefa",
            "742258 b92255 ff6054",
            "493689 435edd 61d3ff",
            "9b3c70 eb62a1 ffb1e7"
        ][vial]+" fffff6")
        brush(im,dye,4,1,"""
        ......#####
        .....#royor#
        .....#rroor#
        ....#wwddGGG#
        ....#GwwdddG#
        .....#wd.GG#
        .....#wd.GG#
        ....#wd..GGG#
        ...#wd.....GG#
        ..#wd.dffdd.GG#
        .#wdfffdfffddG#
        .#wdwwdfffdddsG#
        #wdwwdffffffdsG#
        #wdwdfffdfffssG#
        #wdfffdwwdffssG#
        #dfffffddffsssG#
        .#dfffffffsssG#
        .#dfffsssssbbG#
        ..#dssssssbbG#
        ...##ddddGG##
        .....######""")
        stamp(8,6,"#rrrooo#")
        sigils=[
            ".ww.ww wwGwGw .wGwG. ..wG.. .w.G..",
            "w..ww. wwwwGG w..wwG .w..ww .wwwww .w..wG",
            "..ww.. .wGGw. ..ww.. w.ww.w wwGGww .wwww.",
            ".wwww. wGwGGw wGwwGw wGGwGw .wwww.",
            "...www ..wwwG .wwGw. .wGwG. wwGG.. wG....",
            "..ww.. .ww... .wG... .wwG.w ..wwwG",
            ".....w ...ww. ..wwG. wwww.. GwwG.. wGwG..",
            "w..ww. wwwwG. .wGw.. wwGwG. .G..GG"
        ]
        brush(im,dye,10,13,sigils[vial])
        if n>=28:
            stamp(7,4,"#yoyyoyoy# #orrrrroo#")
            stamp(6,7,".o. .y. oyo .o.")
            stamp(15,7,".o. owy .o.")
            stamp(4,17,"..yoy. #oyyoyoyyoyoyoy# .#rrrrreeerrrr#")
    elif n==12:
        for x,y in [(8,2),(14,10),(3,11)]:
            stamp(x,y,"...#### ..#wyoe# .#wyooe# #wyyeea# #yeeear# #eeaar# .#rrr# ..###")
    elif n==13:
        stamp(2,3,"""
        ........#x#.##..
        ....##.#xx##yx#..
        ....#x##Ax#yxA#..##
        ...#yxA#AxyyAA###x#
        ..#xAxxxyxxxA#yxAA#
        ..#AxAxyxAxxAAxAt#
        ..#AAxAxtAAAxAtA#
        ..#tAxAAtAtttAt##
        .#tAAtgtgtttttgg#
        .#ottggygtyyoggo#
        #Atteeooyoogtttt#
        #ttAAtggggtAxAtgt#
        #gxAtAxyxxAtAttg#
        .#ttggtAAtggggg#
        ..###..###.####
        """)
    elif n==14:
        stamp(2,3,"""
        .......######...
        ...w..#rreree#....d
        ..www.#aooeea#..
        ...w..#rreeea#..
        ......#dddddd#
        ......#dwwwwG#
        ....##dw....dG##..
        ...#dww.G..gdGG#...
        ..#dwwgwwdggggGG#
        .#dwwddgggTgGGGGG#
        .#dwdgGgGGgGGGGVG#
        .#dwgGGGGGGGGVgVG#
        .#dGgGGVGVgVVGVVG#
        ..#ddgggVVVVVVGG#
        ...#GGGGGGGGGGG#
        ....###########
        """)
    elif n==16:
        line('#',(4,20),(11,9),(16,4),(22,2))
        line('#',(2,20),(10,8),(15,3),(22,1))
        line('r',(3,20),(10,9),(15,4),(21,2))
        line('o',(7,14),(12,7),(17,3))
        line('G',(21,3),(21,13))
        stamp(18,12,".##. #kk# #ww# .##.")
        stamp(1,11,"""
        ....#####
        ...#aoeoo#
        ..#aoyeya#
        ..#rooaoa#
        .#baeeao#
        #baB####
        #ab#
        #b#
        .#
        """)
    elif n==17:
        stamp(2,2,"""
        .......######
        ......#aeyoa#
        .....#a#####a#
        ...###a#####a###
        ..#aeoyyyyooooea#
        .#aooeeeeeeeeeeaa#
        .#aeeeeeeerreeera#
        .#areeeeerrrerrra#
        .#arrrr#ooo#rrrrb#
        .#barrr#yoy#rrrab#
        #abBbaa#ooo#aabBbB#
        #rbBrra#####aarbbB#
        #rbBreeerrrreeebbB#
        #abBreerrrrrerrbbB#
        #abBaaarrrrrraabbB#
        .#bBBBBBBBBBBBBbb#
        ..#bbbbbbbbbbbbb#
        ...#############""")
    elif n==18:
        stamp(2,3,"""
        ..######....######
        .#wwwwyy#..#yywwww#
        #rwywwyyw##wywwwyyr#
        #rwreeeeyyyeeeeryyr#
        #rwwwyyywoyywwwyyyr#
        #rwrrerywoyyrrreeyr#
        #rwyyyyywoywwwwyyyr#
        #rwrrrewwoeweerewyr#
        #rwwwwywwoyyyyyyyyr#
        #rwyeryywoyeeerrwyr#
        #rwywwyywoyywwywwyr#
        #ryyyywwwoywwwyyyyr#
        #aaaarrrryerraaaaab#
        #bbbbbbrrrrbbbbbbbb#
        .######brrb########
        .......####""")
        stamp(12,13,"#sk# #sk# #sk# #k.k")
    elif n==19:
        stamp(2,2,"""
        ........####
        .......#TddG#
        ...##..#TddG#..##
        ..#TT##dddddG##Td#
        .#TdddgggggggdddG#
        .#ddgggGGGGGggggG#
        ..#dggG#####GggG#
        ..#dgG#.....#GgG#
        ##dggG#.....#GggG##
        #TdgG#.......#GggdG#
        #TdgG#.......#GggdG#
        ##gggG#.....#GggG##
        ..#ggG#.....#GgG#
        ..#dgGG#####GGgG#
        .#ddggGGGGGGGggGG#
        .#ggG##gggggg##gg#
        ..###..#gggG#..##
        .......#gggG#
        ........####""")
    elif n==23:
        stamp(2,2,"""
        .................##
        ..............###TG#
        .............#ddGG#
        ...........##TTG##
        .........##TTdG#
        .......##TTdgG#
        ....###TTddgG#
        ...#wwyTTgGG#
        ...#wywTTgG#
        ###ywwywwwy###
        #ywyyyyyyyyyo#
        .##wyyyooyy##
        ...#yyoooo#
        ...#yyooyy#
        ..#yyoo#oyy#
        ..#yo##.##o#
        ..###.....##
        """)
    elif n==24:
        stamp(2,2,"""
        ........####
        .......#wfss#
        ......#wwffsk#
        ..#####wffssk#####
        .#wwwffwffsskwfffs#
        #wwffffffssswfffssk#
        #wffffffsssfffffssk#
        #ffssffyooyssffsskk#
        .#ssffoyyyyoossskk#
        ..##fsooyyyookkk##
        ....#ffooyooksf#
        ...#fffffksfffff#
        ..#wwfffsskffffss#
        ..#fffssssksffssk#
        ..#fssskk##kskkk#
        ...####....#####""")
        stamp(10,17,"..# .#x# #xt# #A#")
    elif n==25:
        stamp(4,2,"""
        .####..####
        #wssk##skks#
        #fssk##skks#
        .#fsskskks#
        ..#fsssssk#
        ...#ksskk#
        ...###### 
        ..#owyyoo#
        .#wwoeeooo#
        #wyeoooyreo#
        #yyoooyyreo#
        #oyyoeyyreo#
        #ooyreoyreo#
        .#ooeeeyea#
        ..#ooyyea#
        ...######""")
        stamp(9,11,".rrr. royyr royor rryrr .aaa.")
    elif n==26:
        stamp(2,3,"""
        .......###.##
        ...####wff#fs###
        ..#wsffwwsfwfffs#
        .#wwffffwsfwfffs#
        #wwffffffsfwffsfk#
        #ffffffsfssffskssk#
        #ffsfffsfssffskssk#
        .#fsfffsfssfskskk#
        ..#kffssfsffskkk#
        ...#ksfssffskkk#
        ....#ksssssskk#
        .....#ffffffk#
        ....#sskkkkkk#
        .....########""")
    elif n==27:
        stamp(1,2,"""
        ........###### 
        ......##Tddddd##
        .....#dggGGGGggG#
        ....#dgG#eoyo#GgG#
        ...#dgG#yywwwy#GgG#
        ...#dg#yyoreeyy#gg#
        ###dgG#yor##aoy#ggG###
        #TddgG#or#Td#ro#ggGgg#
        ###ggG#or#gg#ao#ggG###
        ...#gg#yrr##aoy#gg#
        ...#ggG#oooooy#GgG#
        ....#ggG#aeea#Ggg#
        .....#ggGGGGGGgg#
        ......##gggggg##
        ........######
        """)
    return im

if __name__=="__main__":
    sheet("icons",[icon(i) for i in range(31)],31)
