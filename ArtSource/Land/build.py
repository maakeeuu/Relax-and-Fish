"""Execute in the source tree with py build.py [world indexes].
The files are drawing sheets sharing the same current pen, image, palette and brush library."""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
import paint
source=Path(__file__).parent
for sheet in ['dawn','banks','lagoon','colors','orbit','ranges','villages']:
    file=source/(sheet+'.py')
    exec(compile(file.read_text(encoding="utf-8-sig"),file,'exec'),paint.__dict__)
for i in list(map(int,sys.argv[1:])) or range(10):
    print('Shore',i,flush=True)
    paint.load_theme(i)
    paint.upper()
    paint.skyline()
    paint.coast()
    paint.below()
    for key,dims in {'sky':(480,270),'far':(960,270),'near':(1200,270),'lit':(1200,270),'reef':(480,540)}.items():
        with paint.Image.open(paint.dst/f'{key}{i}.png') as art:
            assert art.mode=='RGBA' and art.size==dims and art.getbbox(),(i,key)
            if key=='sky':assert art.getchannel('A').getextrema()==(255,255)
            if key=='reef':assert not art.crop((95,0,385,540)).getbbox()
            if key=='near':assert all(art.getpixel((x,168))[3] for x in range(35,972))
    if paint.work.exists():paint.preview()
