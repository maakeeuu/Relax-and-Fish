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
        ......#wTTxxxxxttA.#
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
        """.replace('A.#','A##'))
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
        ..#oolokooeeooyoa#
        .#oyyyekeyooyya##
        .#ayyyokoooaa##
        ..#aooeoa##
        ..#aeaa##
        ...###
        """.replace("l","e"))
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
    return im

if __name__=="__main__":
    sheet("icons",[icon(i) for i in range(28)],28)
