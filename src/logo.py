"""Draws the Safi Ullah Recovery logo files (text converted to outlines)."""
import sys,io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONT,OUT=sys.argv[1],sys.argv[2]
def text(s,size,x,y,wght,wdth,track=0):
    f=inst(TTFont(FONT),{'wght':wght,'wdth':wdth}); gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm; d=''
    for c in s:
        g=cm[ord(c)]; p=SVGPathPen(gs,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')); gs[g].draw(TransformPen(p,(k,0,0,-k,x,y))); d+=p.getCommands(); x+=gs[g].width*k+track
    return d,x-track
# The S is a tow hook: a ring at the top, a sharpened tip at the bottom.
def hook(c,ring): return (f'<path d="M39.5 14.6C36.9 12.6 34 12 31 12c-7 0-12 4-12 10 0 12.5 26 8 26 21 0 7-6 11-13.5 11-6 0-10.700-2.500-13.200-7" fill="none" stroke="{c}" stroke-width="8.500"/>'
  f'<path d="M14.400 49.300 13.4 36.4 25.6 42.2 22.400 45.200 21 49.500z" fill="{c}"/><circle cx="44" cy="17" r="6" fill="none" stroke="{ring}" stroke-width="4"/>')
INK,PURPLE,LILAC,WHITE='#0C0A12','#7A2BFF','#B99AFF','#FFFFFF'
def svg(w,h,b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Safi Ullah Recovery">{b}</svg>'
badge=f'<rect width="64" height="64" rx="14" fill="{PURPLE}"/>'+hook(WHITE,'#D9C7FF')
a,x1=text('SAFI ULLAH',41,77,33.500,900,76,0)
b,x2=text('RECOVERY',20,77.500,57,700,100,0); gap=(x1-x2)/7
b,x2=text('RECOVERY',20,77.500,57,700,100,gap)
W=round(max(x1,x2)+2)
def put(n,s): open(f'{OUT}/{n}.svg','w').write(s)
put('logo-on-light',svg(W,64,badge+f'<path d="{a}" fill="{INK}"/><path d="{b}" fill="{PURPLE}"/>'))
put('logo-on-dark',svg(W,64,badge+f'<path d="{a}" fill="{WHITE}"/><path d="{b}" fill="{LILAC}"/>'))
put('icon',svg(64,64,badge))
