"""Brasswork, enamels and paper. All positions are in sprite pixels."""
from math import cos, sin, pi
from PIL import Image, ImageDraw
from pixels import DEST, brush, palette

INK = "#151829"
DEEP = "#0e2430"
ENAMEL = "#142c38"
BRASS = ("#522e32", "#905035", "#bf7340", "#e7a44d", "#ffd77b", "#fff4b7")
ENAMELS = ("#102031", "#193746", "#205159", "#306f6b", "#429485", "#8ad8aa")
MAROON = ("#321e30", "#4b2830", "#723631", "#a94c33", "#d87440")
LEAF = palette("sabcdg", "122333 18434c 247269 52af84 aae18c ffe28a")


def new(w, h):
    global image, pen
    image = Image.new("RGBA", (w, h))
    pen = ImageDraw.Draw(image)


def dot(x, y, col):
    pen.point((x, y), col)


def line(col, *xy):
    pen.line(xy, col)


def poly(col, *xy):
    pen.polygon(xy, col)


def box(col, x, y, right, bottom):
    pen.rectangle((x, y, right, bottom), col)


def bevel(col, x, y, right, bottom, k=2):
    poly(col, (x+k, y), (right-k, y), (right, y+k), (right, bottom-k),
         (right-k, bottom), (x+k, bottom), (x, bottom-k), (x, y+k))


def circle(col, cx, cy, r):
    pen.ellipse((cx-r, cy-r, cx+r, cy+r), col)


def half(col, cx, cy, r):
    pen.pieslice((cx-r, cy-r, cx+r, cy+r), 180, 360, col)


def arc(col, cx, cy, r, a, b):
    pen.arc((cx-r, cy-r, cx+r, cy+r), a, b, col)


def radial(x, y, r, a):
    return round(x + r*cos(a)), round(y + r*sin(a))


def rivet(x, y):
    circle(INK, x, y, 3)
    circle(BRASS[1], x, y, 2)
    arc(BRASS[4], x, y, 2, 185, 308)
    circle(BRASS[3], x, y, 1)
    line(BRASS[0], (x-1, y+1), (x+1, y-1))
    dot(x-1, y-1, BRASS[5])


def fliprows(rows):
    return " ".join(row[::-1] for row in rows.strip().split())


def leaf(x, y, right=False):
    rows = """
    ...s..............
    ..sas.............
    ..sbs....sss......
    ..scas.sscds......
    ..sdassccbs.......
    ...scscbbs........
    ....sbass...sssss.
    ..ss.sbs.sssccds..
    .scbs.scaccbbas...
    .sdcbs.sbbasss....
    ..sbcbs.sas.......
    ...sbbbs.sas.sss..
    ....ssssssasscccs.
    ......sss.saccbss.
    ....sscdba.sass...
    ...sccccass.sas...
    ...ssssss....sas..
    ..............sss.
    """
    brush(image, LEAF, x, y, fliprows(rows) if right else rows)


def dial():
    new(148, 98)
    x, y = 74, 72
    # Crown and stacked brass retaining bands.
    for r, c in ((6,INK),(5,BRASS[1]),(4,BRASS[4]),(3,INK)):
        circle(c,74,6,r)
    box(INK,68,6,80,12)
    box(BRASS[1],69,7,79,10)
    for b in range(70,80,2): line(BRASS[4],(b,7),(b,9))
    for r,c in ((66,INK),(65,BRASS[0]),(64,BRASS[2]),(63,BRASS[4]),(62,BRASS[3]),
                (61,BRASS[1]),(60,INK),(59,BRASS[1]),(58,'#762d39'),
                (57,'#ad4540'),(56,'#ec644b'),(54,'#f77c54'),(50,'#ff9b68'),
                (48,'#71323b'),(47,INK),(46,ENAMELS[2]),(45,ENAMELS[1])):
        half(c,x,y,r)
    for r,c,a,b in ((63,BRASS[5],202,243),(64,BRASS[4],215,258),
                    (62,BRASS[5],220,226),(62,BRASS[5],253,257),
                    (63,BRASS[2],300,336),(61,BRASS[2],181,225),
                    (59,BRASS[4],265,321),(63,BRASS[5],281,292),
                    (57,"#ffaf72",202,246)):
        arc(c,x,y,r,a,b)
    # Layered stylised inlet on the dial face, kept below the tick marks.
    for r,c in ((41,'#1a3c48'),(36,'#1b424c'),(31,'#1c4952')):
        half(c,x,y,r)
    for r,c in ((12,'#275359'),(10,'#306061'),(7,'#46726a')):
        circle(c,74,54,r)
    poly('#26565b',(37,61),(44,54),(49,55),(55,50),(66,57),(76,60),
         (83,57),(87,54),(91,55),(96,51),(109,61),(109,68),(37,68))
    poly('#153744',(35,59),(41,58),(43,57),(47,59),(54,58),(60,61),
         (69,63),(82,64),(87,61),(93,61),(97,58),(102,57),(110,54),
         (113,65),(113,70),(35,70))
    box('#1c4d54',34,64,114,72)
    line('#326365',(45,64),(96,64))
    for a,b,h in ((46,53,67),(59,67,65),(75,80,66),(82,86,69),(90,101,66),
                  (56,57,69),(71,82,64),(89,92,68),(39,44,65),(105,108,68)):
        line('#489384' if 68 <= a <= 77 else '#327071',(a,h),(b,h))
    for j in range(41):
        a = pi + pi*j/40
        length = 6 if j%5==0 else 3 if j%2==0 else 2
        c = BRASS[5] if j%5==0 else '#88beb0'
        line(c,radial(x,y,45,a),radial(x,y,46-length,a))
        if j%5==0 and 0<j<40:
            dot(*radial(x,y,37,a),BRASS[3])
    # Base rail, two turned knobs with leaves and a name plate.
    for w,h,c in ((0,0,INK),(1,1,BRASS[0]),(2,2,BRASS[3]),(3,3,BRASS[1]),(4,4,INK),(5,5,ENAMEL)):
        bevel(c,6+w,71+h,142-w,92-h,4)
    for u in (14,134):
        for r,c in ((9,INK),(8,BRASS[1]),(7,BRASS[3]),(6,BRASS[4]),(5,BRASS[0]),(4,ENAMELS[2])):
            circle(c,u,77,r)
        arc(BRASS[5],u,77,7,202,275)
        rivet(u,77)
    leaf(0,51)
    leaf(130,51,True)
    for i in range(2):
        s=1 if i==0 else -1
        start=23 if i==0 else 125
        for k in range(3):
            line(ENAMELS[4-k], (start,77+k*3),(start+s*3,77+k*3),
                 (start+s*5,79+k*3),(start+s*9,79+k*3),(start+s*12,77+k*3))
    for i,c in enumerate((INK,BRASS[1],BRASS[4],BRASS[1],INK,ENAMEL)):
        bevel(c,30+i,73+i,118-i,97-i,5)
    box(ENAMEL,38,78,110,92)
    rivet(35,85)
    rivet(113,85)
    for r,c in ((6,INK),(5,BRASS[1]),(4,BRASS[4]),(3,BRASS[2]),(2,BRASS[0])):
        circle(c,x,y,r)
    circle(BRASS[5],x-1,y-1,1)
    image.save(DEST/"dial.png")


def reel():
    new(234,54)
    for i,c in enumerate((INK,BRASS[0],BRASS[3],BRASS[4],BRASS[1],INK,ENAMEL)):
        bevel(c,22+i,1+i,233-i,53-i,6)
    line(BRASS[5],(34,3),(89,3))
    line(BRASS[5],(106,3),(113,3))
    line(BRASS[2],(181,3),(221,3))
    box(ENAMEL,53,35,221,48)
    line('#2b5456',(51,8),(222,8))
    for i in range(43):
        tx=47+4*i
        h=4 if i%7==0 else 2
        line(BRASS[4] if h==4 else "#6c9484",(tx,15-h),(tx,15))
    for i,c in enumerate((ENAMELS[3],BRASS[1],INK,DEEP)):
        bevel(c,43+i,16+i,220-i,33-i,2 if i<2 else 0)
    rivet(224,13)
    rivet(224,40)
    # Enamel wave chasing just below the fulcrum.
    for j in range(3):
        line(ENAMELS[4-j],(44,37+3*j),(49,37+3*j),(52,39+3*j),
             (55,39+3*j),(58,37+3*j),(61,37+3*j),(64,39+3*j),(69,39+3*j))
    for q in (74,80,86):dot(q,41,ENAMELS[3])
    x,y=22,26
    for r,c in ((23,INK),(22,BRASS[0]),(21,BRASS[2]),(20,BRASS[4]),(19,BRASS[3]),(18,BRASS[1]),
                (17,INK),(16,ENAMELS[4]),(15,ENAMELS[2]),(14,ENAMELS[3])):
        circle(c,x,y,r)
    for r,c,a,b in ((20,BRASS[5],200,263),(21,BRASS[4],209,244),(19,BRASS[5],233,242),
                    (16,ENAMELS[5],217,302),(15,ENAMELS[1],37,158)):
        arc(c,x,y,r,a,b)
    for j in range(8):
        xx,yy=radial(x,y,11,j*pi/4)
        circle(ENAMELS[4],xx,yy+1,3)
        circle(INK,xx,yy,3)
        line(ENAMELS[1],(xx-1,yy+1),(xx+1,yy+1))
    for r,c in ((7,ENAMELS[1]),(6,BRASS[1]),(5,BRASS[4]),(4,BRASS[3])):
        circle(c,x,y,r)
    poly(INK,(20,29),(25,23),(37,36),(32,42))
    poly(BRASS[2],(21,29),(25,24),(36,36),(32,40))
    line(BRASS[5],(26,26),(35,35))
    rivet(x,y)
    for r,c in ((6,INK),(5,MAROON[1]),(4,MAROON[3]),(3,MAROON[4])):
        circle(c,35,39,r)
    arc(BRASS[4],35,39,4,187,269)
    circle(MAROON[2],36,40,2)
    dot(33,37,BRASS[5])
    image.save(DEST/"reel.png")


def trim():
    new(72,24)
    for left in (True,False):
        def segment(c,*coords):
            line(c,*[(x if left else 71-x,y) for x,y in coords])
        segment(INK,(2,14),(7,13),(10,15),(19,15),(25,13),(31,14))
        segment(BRASS[3],(2,13),(7,12),(10,14),(19,14),(25,12),(31,13))
        segment(BRASS[5],(11,14),(16,14))
        segment(ENAMELS[4],(9,18),(14,18))
        segment(ENAMELS[4],(21,17),(25,17))
        segment(ENAMELS[5],(17,19),(19,19))
        segment(BRASS[5],(0,11),(0,11))
    leaf(12,0)
    leaf(42,0,True)
    brush(image,palette("rbopasw", "ff6248 bd3942 ff9970 ffe6ac 91c9b5 122333 fff7d5"),31,0,"""
    .....s.....
    ....srs....
    ....srs....
    ....srs....
    ....sps....
    ....sps....
    ...sppps...
    ..sorrrbs..
    .sorrrrrbs.
    .sowrrrrbs.
    .sorrrrrbs.
    .srrbbbbbs.
    .sbbbbbbbs.
    .swwwwwpas.
    ..swwwpas..
    ...sppas...
    ....sps....
    ....sbs....
    .....s.....
    .....s.....
    """)
    for x1,x2,y,c in ((27,34,19,4),(38,45,19,5),(31,39,21,3),(34,36,23,4)):
        line(ENAMELS[c],(x1,y),(x2,y))
    image.save(DEST/"trim.png")


def journal():
    new(432,222)
    spine = 175
    for i,c in enumerate((INK, MAROON[0], MAROON[2], MAROON[4], MAROON[3], MAROON[1], INK)):
        bevel(c, i, i, 431-i, 221-i, 7-i//2)
    # Stacked leaves peep out at each long edge.
    for i,c in enumerate(("#945940", "#c4844b", "#ffcb81", "#ffde93", "#ecd39b")):
        bevel(c,4+i,33+i,426-i,188-i,4)
    for x,c in ((5,"#f8c782"),(7,"#ffdf9a"),(424,"#c1804b"),(426,"#f4af61")):
        line(c,(x,39),(x,179))
    for y,h in ((42,19),(74,10),(91,37),(160,13)):
        line("#e6a764",(6,y),(6,y+h))
        line("#ae6f3a",(425,y),(425,y+h//2))
    # Cream paper and indigo flyleaf, joined by gathered thread.
    box("#ffedcc",8,33,spine,188)
    box(ENAMEL,spine,33,423,188)
    box("#fff5d7",9,36,10,183)
    box("#fbdaa3",8,34,8,186)
    box("#173744",421,33,423,188)
    line(ENAMELS[3],(423,34),(423,187))
    for dx,c in enumerate(("#fae6c1", "#f7deaf", "#e7ba81", "#c18a56", "#7d4d36",
                            "#4b2d2b", "#141b2a", "#091c27", "#112a33", "#193c41", "#1a353d")):
        line(c,(spine-5+dx,34),(spine-5+dx,187))
    for j in range(9):
        y=41+j*17
        circle("#c48952",spine-5,y,2)
        circle("#512e27",spine-5,y,1)
        circle("#305b59",spine+5,y,2)
        circle(INK,spine+5,y,1)
        line("#543530",(spine-5,y+1),(spine-2,y+2),(spine+2,y+2),(spine+5,y+1))
        line("#dca465",(spine-5,y),(spine-2,y+1),(spine+2,y+1),(spine+5,y))
        line("#ffdf92",(spine-4,y),(spine-2,y+1))
    # Side clasps.
    for offset in (0,1):
        right=offset==1
        x=425 if right else 1
        for y in (54,144):
            for i,c in enumerate((INK,BRASS[1],BRASS[3])):
                bevel(c,x+i,y+i,x+6-i,y+22-i,2-i)
            line(BRASS[5],(x+2,y+3),(x+2,y+17))
            line(BRASS[4],(x+3,y+3),(x+4,y+3))
            for dy in (6,16):
                circle(BRASS[1],x+3,y+dy,1)
                dot(x+3,y+dy-1,BRASS[5])
    # Shared leather-bound upper and lower rails.
    for top,bottom in ((4,33),(188,217)):
        bevel(INK,4,top,427,bottom,3)
        bevel(ENAMELS[3],5,top+1,426,bottom-1,2)
        bevel(ENAMEL,6,top+2,425,bottom-2,2)
        for yy in (top+3,bottom-3):
            for x in range(11,420,6):
                line("#2c5251",(x,yy),(x+2,yy))
        for i,col in enumerate((BRASS[0],BRASS[3],BRASS[1])):
            y=bottom-2+i if top==4 else top+i
            line(col,(9,y),(422,y))
        for xx in (37,103,299,365):
            y=bottom-1 if top==4 else top+1
            line(BRASS[4],(xx,y),(xx+17,y))
    # Hand-hammered corner plates.
    for a,b in ((1,1),(-1,1),(1,-1),(-1,-1)):
        def corner(x,y):
            return (x if a>0 else 431-x, y if b>0 else 221-y)
        def edge(c,*path):
            line(c,*(corner(xx,yy) for xx,yy in path))
        def plate(c,*path):
            poly(c,*(corner(xx,yy) for xx,yy in path))
        plate(INK,(0,22),(0,6),(6,0),(24,0),(22,4),(16,4),(13,8),
              (10,8),(8,11),(8,15),(4,18),(4,21))
        plate(BRASS[1],(1,21),(1,6),(6,1),(22,1),(21,3),(15,3),(13,6),
              (9,7),(7,10),(7,14),(3,17),(3,20))
        edge(BRASS[4],(1,18),(1,7),(7,1),(19,1))
        edge(BRASS[3],(2,18),(2,8),(8,2),(19,2))
        edge(BRASS[5],(3,5),(5,3))
        edge(BRASS[3],(4,14),(6,12),(6,10),(10,6),(12,6),(14,4))
        edge(BRASS[2],(4,11),(11,4))
        dot(*corner(6,6),INK)
        dot(*corner(6,5),BRASS[4])
        dot(*corner(5,7),BRASS[3])
        dot(*corner(7,7),BRASS[3])
    # Vermilion bookmark through the upper binding.
    poly(INK,(168,3),(184,3),(184,28),(183,32),(183,39),(176,34),(168,39))
    poly("#912f35",(169,4),(183,4),(183,28),(182,32),(182,37),(176,32),(169,37))
    poly("#d6513e",(170,5),(181,5),(181,35),(176,31),(170,35))
    line("#f98a59",(170,6),(170,34))
    line("#f98a59",(181,6),(181,34))
    line("#b63435",(173,7),(173,32))
    line("#b63435",(179,7),(179,32))
    bevel(INK,167,1,184,6,1)
    box(BRASS[2],168,2,183,5)
    line(BRASS[4],(168,2),(183,2))
    line(BRASS[0],(168,5),(183,5))
    for xx in (170,181): dot(xx,4,BRASS[5])
    # Embroidered drop on the ribbon.
    poly("#ffe4a0",(176,13),(179,19),(179,21),(176,24),(173,21),(173,19))
    poly("#c44932",(176,16),(178,20),(176,22),(174,20))
    dot(176,11,BRASS[5])
    dot(176,26,BRASS[5])
    image.save(DEST/"book.png")


if __name__ == "__main__":
    dial()
    reel()
    trim()
    journal()
