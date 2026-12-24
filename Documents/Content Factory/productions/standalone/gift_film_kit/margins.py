# What each film leaves on the paid services: py margins.py. Prices come from order.py; the counts are assumptions from our three films.
from math import ceil
from order import PICTURE, CLIP_SECOND, VOICE_1K, MUSIC_MINUTE, SCENES
AD, REFUND, SPARE_CLIPS = 27, .04, 1.1      # AD is a guess until real ads run; 1 clip in 10 is made twice
CLAUDE = {'short': 1.5, 'medium': 2, 'long': 3}   # estimate: spend.json of the first real orders replaces it
for k, price, mins in (('short', 49, 1.5), ('medium', 62, 2), ('long', 85, 3)):
    n = SCENES[k]
    clips = n*2//3 * 5.55 * SPARE_CLIPS * CLIP_SECOND      # Rosa: 111 seconds for 20 clips
    pics = (n*1.4 + 4) * PICTURE                           # Rosa: 12 of 30 paintings redone, 4 sheets
    cost = clips + pics + n*67/1000*VOICE_1K + ceil(mins)*MUSIC_MINUTE + CLAUDE[k]
    left = price - price*.029 - .3 - price*REFUND - cost
    print(f'{k:7} ${price}  clips {clips:5.2f}  pictures {pics:5.2f}  Claude {CLAUDE[k]}  AI cost {cost:5.2f}  left before ads {left:5.2f}  after ${AD} ads {left-AD:5.2f}')
