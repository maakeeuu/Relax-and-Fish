"""Panels with eight-pixel fixed corners and six hand-pixelled notebook tabs."""
from PIL import Image, ImageDraw
from instruments import BRASS, INK
from pixels import DEST, brush, palette


def frame(name, bands, core, corner):
    im = Image.new("RGBA",(48,32))
    d = ImageDraw.Draw(im)
    colors = {"o":INK}
    for i,c in enumerate(BRASS):
        colors[str(i)] = c
    for i, (top, left, bottom, right) in enumerate(bands):
        x, y = 47-i, 31-i
        d.line((i,y,x,y),bottom)
        d.line((x,i,x,y-1),right)
        d.line((i,i,i,y-1),left)
        d.line((i,i,x-1,i),top)
    n = len(bands)
    d.rectangle((n,n,47-n,31-n),core)
    # Each edge stops at the metal cap, so the four mirrors require no tiling.
    for sx,sy in ((1,1),(-1,1),(1,-1),(-1,-1)):
        for y,row in enumerate(corner):
            for x,ch in enumerate(row):
                if ch==" ":continue
                xx,yy=(x if sx>0 else 47-x),(y if sy>0 else 31-y)
                col = colors.get(ch)
                if col and ch.isdigit() and (sx<0 or sy<0):
                    shade = (1 if sy<0 else 0)+(1 if sx<0 and x<y else 0)
                    col = BRASS[max(0,int(ch)-shade)]
                d.point((xx,yy),col if col else (0,0,0,0))
        if name=="brass":
            x,y = (4 if sx==1 else 43), (4 if sy==1 else 27)
            d.ellipse((x-2,y-2,x+2,y+2),INK)
            d.rectangle((x-1,y-1,x+1,y+1),BRASS[3])
            d.point((x-1,y-1),BRASS[5])
            d.point((x+1,y+1),BRASS[1])
            d.line((x+1,y-1,x-1,y+1),BRASS[0])
    assert len(im.crop((8,8,40,24)).getcolors()) == 1
    for j in (*range(8), *range(24,32)):
        assert len(im.crop((8,j,40,j+1)).getcolors()) == 1
    for i in (*range(8), *range(40,48)):
        assert len(im.crop((i,8,i+1,24)).getcolors()) == 1
    im.save(DEST/(name+".png"))


def panels():
    a,b,c,d,e,f=BRASS
    outside = (INK,INK,INK,INK)
    frame("brass", [
        outside,(b,b,a,a),(e,d,b,c),(d,c,d,b),(a,a,c,a),
        ("#081827","#081827",INK,INK),("#23505a","#193946","#183641","#193946")
    ], "#102a36", [
        "....oooo",
        "...o1441",
        "..o45443",
        ".o454443",
        "o1544432",
        "o4444310",
        "o344310o",
        "o13320o ",
    ])
    frame("key", [
        outside,(c,c,a,a),("#6cafa0","#498a7f","#122b3a","#14353e"),
        ("#326e70","#2a6363","#1b4150","#1c4351")
    ], "#214d57", [
        "...oooo ",
        "..o3442 ",
        ".o4541o ",
        "o3541o  ",
        "o441o   ",
        "o41o    ",
        "o2o     ",
        "        ",
    ])
    frame("pressed", [
        outside,(d,c,a,a),(f,e,b,c),("#ffe89a","#ffda86","#e8a24d","#f0b857")
    ], "#ffce73", [
        "...oooo ",
        "..o1343 ",
        ".o35542 ",
        "o15543  ",
        "o3543   ",
        "o443    ",
        "o32     ",
        "        ",
    ])
    frame("ivory", [
        ("#8a542e","#8a542e","#573530","#6b3b2a"),
        ("#ffc768","#e4a95c","#b57744","#c78b4b"),
        ("#fff7d7","#fff4d2","#edc383","#f3d094")
    ],"#ffe7b9", [
        "...1111 ",
        "..14543 ",
        ".14543  ",
        "14543   ",
        "1543    ",
        "143     ",
        "13      ",
        "        ",
    ])


def tabs():
    p = palette("oabcdfwstuvrhLKS", 
                "14172b 572c30 98452e cc6b37 f5a549 ffda73 fff7cc "
                "17384a 276074 44a49e 95e3bc e84e40 ff9580 536381 97bdd5 e2f6ff")
    drawings=[
        # A creel with a rolled flap and a clasp.
        """
        .......oooooo.......
        ......ocdfffco......
        .....ocbaooabco.....
        .....oco....oco.....
        ...oooooooooooooo...
        ..obcddffffffddcbo..
        ..ocdfffdddddcccco..
        .obddffddddddcccbbo.
        .obaccdddddcccbbabo.
        .obbaaaaoooaaaabbbo.
        .ocbbbbowffobbbbcco.
        .ocoaabofddobbaabco.
        .oboocbaoooabbcoobo.
        .oaooccccbbbbbbobbo.
        .oaoobcbcbcbcbboaao.
        ..ooobbbbbbbbbbooo..
        ....oaaaaaaaaaao....
        .....oooooooooo.....
        """,
        # A curved cane and red float.
        """
        .............ooooo..
        ...........oodfffco.
        .........oodfdcooLo.
        ........ocfdcoo..Lo.
        .......ocdboo....Ko.
        ......ocfoo......Ko.
        .....ocdo........Ko.
        ....ocdo.........Ko.
        ...ocdo.........oro.
        ...odo..........oro.
        ..ocfoooo......ohhro
        ..obodfuvo.....orrro
        .ocoofwtto.....owwfo
        .obooufsto......oto.
        ocdo.ootto.......o..
        odo....oo...........
        obo.................
        .o..................
        """,
        # Blue notebook with a tiny embroidered fish.
        """
        ...ooooooooooooo....
        ..odfffffffffffco...
        .obowwwwwwwwwwwoo...
        .ocoooooooooooooo...
        .odofttttttttttuo...
        .ocofttttuvvtttuo...
        .oboftttvffwvttuo...
        .odofvtuffffdvtuo...
        .ocofvvfffdodvtuo...
        .obofvtvfffdvttuo...
        .odoftttvvvttttuo...
        .ocofttttttttttuo...
        .obofuuuuuuuuuuvo...
        .oaoooooooooooooo...
        .obowwwwwwwwwwwwo...
        ..ooooohhrooooooo...
        .......orbo.........
        .......o.o..........
        """,
        # Scallop-shaped gilt medal on a red ribbon.
        """
        ...ooooo....ooooo...
        ..ohrhro....ohrhro..
        ..orhhrro..ohrhrbo..
        ...orhhrroorhrbro...
        ...obrrhrorhrbrbo...
        ....obrrbrrbrbbo....
        .....oobffffboo.....
        ......ocdwwdco......
        .....odfwfffdco.....
        ....odwfcdcccdco....
        ....ofwdfwfffcco....
        ....ofcdfwfdccbo....
        ....ofcdfcfdccbo....
        ....oddcfdfdcdbo....
        .....ocdcccdffo.....
        ......oocffcoo......
        ........oooo........
        """,
        # Question on a rolled navigation chart.
        """
        .....oooooooooooo...
        ....ocdfffffffdcco..
        ...odfwwwwwwwwfoco..
        ...ofwwwsssswwfooo..
        ...ofwwsswwsswfo....
        ...ofwwsswwsswfo....
        ...ofwwwwwsswwfo....
        ...ofwwwwsswwwfo....
        ...ofwwwwsswwwfo....
        ...ofwwwwwwwwwfo....
        ...ofwwwwsswwwfo....
        ...ofwwwwsswwwfo....
        .ooooooooooooofo....
        odbdfwwwwwwwwdfo....
        ocoocdfffffffdo.....
        .ooobcccccccbo......
        ....ooooooooo.......
        """,
        # Brass ratchet on a steel hub.
        """
        ........oooo........
        ....oo..offo..oo....
        ...offooffdcooffo...
        ..ofwfffdccccfdcbo..
        ...offdcsssscdcco...
        ...ofdcsttttscdco...
        .oofdcstKSSKtscdcoo.
        offfdctKSooSKtcdffco
        ofddcstSooooStscccco
        occccstKooooKtscccbo
        .oocdcttKooKttcddoo.
        ...odcsttttttscco...
        ...ofdcsttttscdco...
        ..ofwffcssssccddco..
        ...ofcooddccoocco...
        ....oo..odco..oo....
        ........oooo........
        """
    ]
    im = Image.new("RGBA",(120,20))
    for i,art in enumerate(drawings):
        rows=art.strip().split()
        assert all(len(row)==20 for row in rows), [(row,len(row)) for row in rows if len(row)!=20]
        brush(im,p,i*20,(20-len(rows))//2,art)
    im.save(DEST/"ticks.png")


if __name__=="__main__":
    panels()
    tabs()
