"""Draws the AH Breakdown Recovery logo files (text converted to outlines)."""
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
INK,BLUE,SKY,WHITE='#090C12','#1263E6','#4C93FF','#FFFFFF'
SK='transform="translate(11 0) skewX(-10)"'
def svg(w,h,b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="AH Breakdown Recovery">{b}</svg>'
ah,x0=text('AH',74,0,53,900,72,-1)
a,x1=text('BREAKDOWN',35,x0+9,24.500,900,78,0)
b,x2=text('RECOVERY',35,x0+9,53,900,78,0);b,x2=text('RECOVERY',35,x0+9,53,900,78,(x1-x2)/7)
W=round(x1+13)
line=lambda c:f'<path d="M0 58h{x1:.1f}v4H0z" fill="{c}"/>'
def put(n,s): open(f'{OUT}/{n}.svg','w').write(s)
def logo(dark,blue): return svg(W,64,f'<g {SK}><path d="{ah}" fill="{dark}"/><path d="{a}{b}" fill="{blue}"/>{line(blue)}</g>')
put('logo-on-light',logo(INK,BLUE));put('logo-on-dark',logo(WHITE,SKY))
k,x=text('AH',39,0,0,900,72,-1)
put('icon',svg(64,64,f'<rect width="64" height="64" rx="14" fill="{BLUE}"/><g transform="translate({32-x/2-3:.2f} 43) skewX(-10)"><path d="{k}" fill="{WHITE}"/><path d="M0 5h{x:.1f}v3.500H0z" fill="{INK}"/></g>'))
print('logo width',W)
