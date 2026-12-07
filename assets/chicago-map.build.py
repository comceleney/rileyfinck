# Chicago map for Riley's site: city outline from the City of Chicago community-area boundaries,
# Lake Michigan to the east, pins for Loyola (Lake Shore Campus) and Chicago Waldorf School.
import json, math
from shapely.geometry import shape, LineString, Polygon
from shapely.ops import unary_union
d=json.load(open('chicago-community-areas.geojson.json'))
city=unary_union([shape(f['geometry']).buffer(0) for f in d['features']]).buffer(0.0004).buffer(-0.0004)
city=city.simplify(0.0012)
minx,miny,maxx,maxy=city.bounds
k=math.cos(math.radians((miny+maxy)/2))
H=440; pad=18
s=(H-2*pad)/(maxy-miny)
mapw=(maxx-minx)*k*s
W=int(pad+mapw+180)
ox=pad; oy=pad
def P(lon,lat): return (ox+(lon-minx)*k*s, oy+(maxy-lat)*s)
def path(g):
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    out=[]
    for p in polys:
        if p.area<1e-6: continue
        pts=[P(x,y) for x,y in p.exterior.coords]
        out.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z')
    return ''.join(out)
# shoreline: easternmost city point per latitude row, down to where the shore meets Indiana
shore=[]
lat=maxy; step=(maxy-miny)/300
while lat>41.70:
    ln=LineString([(minx-1,lat),(maxx+1,lat)]).intersection(city)
    if not ln.is_empty:
        xs=[c[0] for g in (getattr(ln,'geoms',[ln])) for c in g.coords]
        shore.append(P(max(xs),lat))
    lat-=step
lake=[(W, -1), (shore[0][0],-1)] + shore + [(W, shore[-1][1])]
lakepath='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in lake)+'Z'
loy=P(-87.6577,41.9997); cws=P(-87.6687,41.9764); loop=P(-87.6298,41.8815)
lx=W-150; cy2=cws[1]+34
ink="#2F4A2B"
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="chi-title">
<title id="chi-title">Map of Chicago with two places marked on the North Side near the lakefront: Loyola University Chicago's Lake Shore Campus in Rogers Park and, just south of it, the Chicago Waldorf School in Edgewater</title>
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="#F4F2EA"/>
<path d="{lakepath}" fill="#E3EEF0"/>
<text x="{W-16}" y="{H*0.5:.0f}" font-family="Roboto, system-ui, sans-serif" font-size="10" letter-spacing="1.5" fill="#4E7480" text-anchor="end" transform="rotate(90 {W-16} {H*0.5:.0f})">LAKE MICHIGAN</text>
<path d="{path(city)}" fill="#C9D3BC" stroke="{ink}" stroke-width="1.2" stroke-linejoin="round"/>
<circle cx="{loop[0]:.1f}" cy="{loop[1]:.1f}" r="3" fill="{ink}" opacity=".55"/>
<text x="{loop[0]-7:.1f}" y="{loop[1]+3.5:.1f}" font-family="Roboto, system-ui, sans-serif" font-size="12" fill="#3D4A38" text-anchor="end">Downtown</text>
<path d="M{loy[0]+5:.1f} {loy[1]:.1f}H{lx-4:.1f}" stroke="{ink}" stroke-width=".8"/>
<path d="M{cws[0]+5:.1f} {cws[1]:.1f}L{cws[0]+14:.1f} {cy2:.1f}H{lx-4:.1f}" fill="none" stroke="{ink}" stroke-width=".8"/>
<circle cx="{loy[0]:.1f}" cy="{loy[1]:.1f}" r="8" fill="#EAAA00" opacity=".35"/>
<circle cx="{loy[0]:.1f}" cy="{loy[1]:.1f}" r="4.5" fill="#5A0722" stroke="#fff" stroke-width="1.8"/>
<circle cx="{cws[0]:.1f}" cy="{cws[1]:.1f}" r="8" fill="#E9C58A" opacity=".5"/>
<circle cx="{cws[0]:.1f}" cy="{cws[1]:.1f}" r="4.5" fill="{ink}" stroke="#fff" stroke-width="1.8"/>
<text x="{lx:.1f}" y="{loy[1]-2:.1f}" font-family="Roboto, system-ui, sans-serif" font-size="15" font-weight="700" fill="#1F2A1C">Loyola University</text>
<text x="{lx:.1f}" y="{loy[1]+11:.1f}" font-family="Roboto, system-ui, sans-serif" font-size="13" fill="#3D4A38">Lake Shore Campus</text>
<text x="{lx:.1f}" y="{cy2+4:.1f}" font-family="Roboto, system-ui, sans-serif" font-size="15" font-weight="700" fill="#1F2A1C">Chicago Waldorf</text>
<text x="{lx:.1f}" y="{cy2+17:.1f}" font-family="Roboto, system-ui, sans-serif" font-size="13" fill="#3D4A38">School, Edgewater</text>
<text x="{pad}" y="{H-pad}" font-family="Roboto, system-ui, sans-serif" font-size="10" fill="#3D4A38">↑ N</text>
</g></svg>'''
open('chicago-map.svg','w').write(svg)
print(len(svg), loy, cws, s)
