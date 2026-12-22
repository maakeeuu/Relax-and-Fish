"""Шляпа с пёрышком. Точки хвата от левого верхнего угла кадра."""
from pixels import *
ink=palette("#bBraOfyswTtcdpQPKhAmg","252139 482436 773a37 b05d37 dc823b f5b54a ffdb72 fff3aa f4ceb0 fff5dd 195065 2a8384 4db5a0 92dcc1 523554 384361 55658a 713046 b83342 f25443 ff8952 ea9865")
# hat, face, earring
portrait="""
.........bb.bbb
.......bbfObfOOb
......bOafyssyfOb
......bOfyffyysyb
.....bOafyfyffyffb
.....bhKKhhhhhAAhb
...bbBaKhhAAAAhKOObbb
.bbOfOafffyffyysyyssfb
bOfyyfyfyyffyffyffOab
.bbarrrBBBBBbbrraab
....#BbrbBrrBBBb#
....#bbBbbrggggmg#
.....#BbgmBss#wsb
.....#bbmgsms##sgb
......#bfBggsswsb
.......#sbBmsssb
"""
# Wading jacket, belt and satchel
coat="""
...##bbbb###
..#ahAAAAAAh#
.#BKhhmmAAAhb#
.#bKKhhhhhKTc#
.#bTtTKKKcttc#
.#btcttttcTtc#
.#btTTttccTtd#
.#TtTtTTtcTtc#
.#TtttTtTttTTb
.#bBBbrbOfbaB#
#TttTtTTtfTtc#
#TtTtctttbctc#
.##TTT##TttT##
...###..####
"""
satchel="""
..bbbbb
.bOOaaab
brOyfabrb
bafarfab
brabr#b#
bBbraBb#
bBrfObb#
bBraBb#
.bBBBb#
..bbb#
"""
feather="""
....#
...#d#
..#dc#
.#ddt#
.#ct#
.#t#
.##
"""
# Each pair of boot prints is posed separately. x,y are joint centres.
walking=[
  ((19,34,14,36),(24,34,27,38),0),
  ((17,34,14,37),(24,34,24,38),1),
  ((22,34,18,36),(22,34,20,38),0),
  ((24,34,26,38),(19,34,14,36),0),
  ((24,34,24,38),(17,34,14,37),1),
  ((22,34,20,38),(22,34,18,36),0),
]
# Scarf bends with the cast
tails=[
[(16,23),(12,23),(8,25),(5,25)],[(16,23),(11,24),(7,24),(4,23)],
[(16,23),(11,24),(7,23),(4,22)],[(16,23),(11,23),(8,24),(5,24)],
[(16,23),(11,22),(6,23),(3,22)],[(16,23),(11,22),(6,22),(2,20)],
[(16,23),(10,22),(6,21),(2,21)],[(16,23),(11,22),(6,23),(2,23)],
[(16,23),(10,23),(6,22),(3,20)],[(16,23),(11,23),(6,21),(2,21)],
[(16,23),(12,24),(9,27),(7,27)],[(16,23),(12,25),(10,28),(8,28)],
[(16,23),(11,25),(10,28),(9,29)],[(16,23),(10,23),(7,20),(4,20)],
[(16,23),(11,22),(6,21),(4,19)],[(16,23),(11,22),(7,23),(3,22)],
[(16,23),(11,23),(8,24),(5,26)],[(16,23),(11,23),(8,24),(5,25)],
[(16,23),(11,23),(8,22),(4,22)]]
# chest offsets, head offsets, bent elbow and hand
poses=[
(0,0,0,0,22,28,27,26),
(0,0,0,0,22,28,27,26),
(0,-1,0,0,22,27,27,25),
(0,0,0,0,22,28,27,26),
(0,0,1,0,21,28,25,26),
(0,1,1,0,22,29,26,27),
(0,0,1,0,23,27,28,25),
(0,0,1,0,24,27,29,24),
(0,1,1,0,23,28,28,26),
(0,0,1,0,22,28,27,26),
(-1,1,-1,0,23,28,28,25),
(-2,0,-1,0,23,26,27,21),
(-3,-1,-1,0,23,23,23,17),
(0,-1,1,0,25,23,30,18),
(2,0,2,0,27,24,33,23),
(2,1,2,0,26,27,32,28),
(1,1,2,0,25,28,31,27),
(-1,0,0,0,22,27,28,22),
(-2,0,-1,-1,21,26,26,20)]
def draw(i):
    im=sprite(40,40,ink)
    def stamp(x,y,d): brush(im,ink,x,y,d)
    def line(key,w,*pts): stroke(im,ink,key,pts,w)
    x,y,a,b,ex,ey,hx,hy=poses[i]
    if 4<=i<10: far,near,_=walking[i-4]
    elif 10<=i<16: far,near=(25,34,26,38),(17,34,14,38)
    else: far,near=(23,34,23,38),(18,34,17,38)
    for k,(kx,ky,fx,fy) in enumerate((far,near)):
        start=(22-3*k+x,30+y)
        line("#",6,start,(kx,ky),(fx,fy))
        line("Q" if k else "p",4,start,(kx,ky),(fx,fy))
        if k: line("P",2,(kx,ky-2),(kx+1,ky))
        stamp(fx-2,fy-3,"""
        #raa#
        #Bra##
        #BBraab
        .######""" if k else """
        #BBB#
        #bBB##
        #bbBBab
        .######""")
    stamp(13+x,20+y,coat)
    stamp(9+x,22+y,satchel)
    stamp(10+x+a,6+y+b,portrait)
    stamp(12+x+a,7+y+b,feather)
    if i==3: stamp(23+x+a,18+y+b,"ss bb")
    pts=[(u+x,v+y) for u,v in tails[i]]
    line('b',4,*pts)
    line('h',3,*pts)
    line('A',1,*[(u,v-1) for u,v in pts])
    u,v=pts[-1]
    stamp(u-2,v-2,"""
    .bb
    bAmm
    .hh
    bKhh
    .bb""")
    stamp(14+x,20+y,"""
    .bbhbb
    bhAmAAhhhhhb
    bAhhhAmAAhhb
    .bKKhhhhKKb
    ...bbKKbb""")
    # rolled sleeve
    arm=[(19+x,25+y),(ex,ey),(hx,hy)]
    line("#",7,*arm)
    line("T",5,*arm)
    line("t",4,*[(u,v-1) for u,v in arm])
    line("c",2,(18+x,24+y),(20+x,24+y))
    line("c",1,(ex,ey-2),(hx,hy-2))
    stamp(hx-3,hy-2,"""
    .#bbb
    #dssfb
    #cgsfb
    #tggb
    .###""")
    return im
if __name__=="__main__":
    sheet("hero",[draw(i) for i in range(len(poses))],19)
