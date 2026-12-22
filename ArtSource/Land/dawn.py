def willow():
    global sky,puff,far,house
    sky=[(0,'5087ad'),(47,'9acacc'),(84,'ffd9a1'),(122,'ffae82'),(201,'e08081')]
    puff=pal('c196ae e1a6a4 f7bbb0 ffcea4 ffe7ba')
    far=pal('c99298 e6a29a d89191 9b849c 686c85 3a5b70 2a4259')
    house=pal('847191 edae86 7a6381 ffdba3')
def preview():
    get=lambda n:Image.open(dst/f'{n}{world}.png').convert('RGBA')
    s=get('sky')
    for n,lft in [('far',162),('near',540)]:
        if (dst/f'{n}{world}.png').exists():s.alpha_composite(get(n).crop((lft,0,lft+480,270)))
    s=s.crop((0,0,480,184))
    s.resize((1440,552),Image.Resampling.NEAREST).save(work/('day.png' if world==0 else f'day{world}.png'))
    s.save(work/f'harbour{world}.png')
    if (dst/f'near{world}.png').exists():
        s=Image.new('RGBA',(1200,184))
        for x in range(0,1200,480):s.alpha_composite(get('sky'),(x,0))
        s.alpha_composite(get('far'))
        s.alpha_composite(get('near'))
        s.save(work/('shore.png' if world==0 else f'shore{world}.png'))
