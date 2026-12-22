from paint import *
exec((Path(__file__).parent/'dawn.py').read_text(encoding="utf-8-sig"),__import__('paint').__dict__)
import paint as p
p.world=0
p.willow()
heavens()
distant()
p.preview()
exec((Path(__file__).parent/'banks.py').read_text(encoding="utf-8-sig"),p.__dict__)
p.coast()
p.preview()
exec((Path(__file__).parent/'lagoon.py').read_text(encoding="utf-8-sig"),p.__dict__)
p.reef=pal('0c2034 112d47 214d60 1c625a 6dad7f ae6365 ef966f')
p.below()
