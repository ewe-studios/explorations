"""Run from project root with HarfBuzz CLI installed. Estimate ink at design resolution."""
from pathlib import Path
import json, subprocess
view=Path('View.luau').read_text()
def check(cx,cy,width,height,size,*strings):
    font='Bangers' if size>=28 else 'Barlow'
    for string in strings:
        assert string in view or string in ('88:88','99')
        glyphs=json.loads(subprocess.check_output(['hb-shape',f'assets/{font}.ttf',string,
            '--font-size='+str(size*100),'--output-format=json','--show-extents']))
        pen=0
        bounds=[]
        for g in glyphs:
            assert g['g']!='.notdef'
            x=pen+g['dx']+g['xb']
            y=g['dy']+g['yb']
            bounds.append((x,x+g['w'],y,y+g['h']))
            pen+=g['ax']
        left,right,top,bottom=zip(*bounds)
        ink=(max(right)-min(left))/100
        limit=min(width,2*(min(cx,1280-cx)-16))
        fit=min(1,limit/ink)
        baseline=cy-size*.34*(1-fit)
        y0,y1=baseline-max(top)*fit/100,baseline-min(bottom)*fit/100
        assert 16<=cx-ink*fit/2 and cx+ink*fit/2<=1264
        assert height[0]<=y0<=y1<=height[1],(string,y0,y1)
        print(f'{ink:6.1f} -> {ink*fit:5.1f}   rows {y0:.1f}..{y1:.1f}   {string}')
check(175,90,302,(0,720),80,'SUNBREAK')
check(489,658,244,(610,677),42,"QUICK MATCH","FREE PRACTICE")
check(1174,52,128,(20,65),22,'N    NIGHT','N    DAYLIGHT')
check(1176,51,126,(23,62),22,'N    NIGHT','N    DAYLIGHT')
check(58,69,44,(26,81),41,'99')
check(207,64,82,(34,73),27,'88:88','FREE')
check(94,688,119,(661,699),21,'ESC    MENU')
check(545,688,510,(661,699),21,'ARROWS  MOVE    HOLD S  PRESS    C  SWITCH    SPACE  BURST','ARROWS  MOVE    W  THROUGH    A  LOB    SPACE  BURST')
check(640,632,270,(608,642),21,'TAP THE PITCH OR USE ARROWS')
check(1173,688,111,(661,699),22,'S   PASS','HOLD D  SHOOT','B   BIKE','PRESS')
check(640,699,1160,(660,711),19,'LEFT / RIGHT    SELECT           ENTER    PLAY')
