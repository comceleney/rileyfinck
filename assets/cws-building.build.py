# Line illustration of the Chicago Waldorf School (former Lyman Trumbull School, Dwight H. Perkins, 1908-09),
# Foster Ave. facade, drawn from the City of Chicago landmark designation report's description.
W,H=360,240
G=206           # ground line
TOP=78          # main cornice
FL=[TOP,110,142,174,G-10]  # floor lines: 4 stories above a stone base
ink="#1F4E5F"; brick="#E4CFAE"; brick2="#D3B68C"; stone="#EFE6D3"; glass="#DCE8EA"; sky="#E3EEF0"
o=[]
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="cws-title">')
o.append('<title id="cws-title">Line illustration of the Chicago Waldorf School building: a four-story Prairie School brick building with two towers framing a central entrance</title>')
o.append(f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath><pattern id="b" width="6" height="8" patternUnits="userSpaceOnUse"><rect width="6" height="8" fill="'+brick+'"/><rect y="4" width="6" height="4" fill="'+brick2+'" opacity=".55"/></pattern></defs><g clip-path="url(#c)">')
o.append(f'<rect width="{W}" height="{H}" rx="18" fill="{sky}"/>')
o.append(f'<rect x="0" y="{G}" width="{W}" height="{H-G}" fill="#DCE8EA"/><path d="M0 {G}H{W}" stroke="{ink}" stroke-width="1.2"/>')
X0,X1=34,326        # main block
T1,T2=118,214       # tower left x (towers 28 wide)
TW=28; TT=46
# main block
o.append(f'<rect x="{X0}" y="{TOP}" width="{X1-X0}" height="{G-TOP}" fill="url(#b)" stroke="{ink}" stroke-width="1.4"/>')
# stone base
o.append(f'<rect x="{X0}" y="{G-10}" width="{X1-X0}" height="10" fill="{stone}" stroke="{ink}" stroke-width="1"/>')
# horizontal terra cotta bands (between 1st/2nd and 3rd/4th floors) + cornice coping
for y in (FL[3], FL[1]):
    o.append(f'<rect x="{X0}" y="{y-2}" width="{X1-X0}" height="4" fill="{stone}" stroke="{ink}" stroke-width=".8"/>')
o.append(f'<rect x="{X0-2}" y="{TOP-4}" width="{X1-X0+4}" height="5" fill="{stone}" stroke="{ink}" stroke-width="1"/>')
# window bays: solid end walls, then a bay of five tall windows on each side of the towers
def bay(x0,x1):
    n=5; gap=3; w=(x1-x0-gap*(n+1))/n
    for f in range(4):
        y0=FL[f]+5; y1=FL[f+1]-5
        for i in range(n):
            x=x0+gap+i*(w+gap)
            o.append(f'<rect x="{x:.1f}" y="{y0}" width="{w:.1f}" height="{y1-y0}" fill="{glass}" stroke="{ink}" stroke-width=".7"/>')
    # deep piers framing the bay
    for x in (x0,x1):
        o.append(f'<rect x="{x-2.5}" y="{TOP}" width="5" height="{G-10-TOP}" fill="{brick2}" stroke="{ink}" stroke-width=".8"/>')
END=20
bay(X0+END, T1-6)
bay(T2+TW+6, X1-END)
# end-wall scuppers
for x in (X0+END, T1-6, T2+TW+6, X1-END):
    o.append(f'<rect x="{x-3}" y="{TOP-1}" width="6" height="8" fill="{stone}" stroke="{ink}" stroke-width=".7"/>')
# towers: battered (slightly tapered), rising above the roofline, stone caps
for tx in (T1,T2):
    b=2
    o.append(f'<path d="M{tx-b} {G-10} L{tx+1} {TT} H{tx+TW-1} L{tx+TW+b} {G-10} Z" fill="url(#b)" stroke="{ink}" stroke-width="1.4"/>')
    o.append(f'<rect x="{tx-1}" y="{TT-6}" width="{TW+2}" height="7" fill="{stone}" stroke="{ink}" stroke-width="1"/>')
    for y in (FL[0]-18, FL[1]+8, FL[2]+8):
        o.append(f'<rect x="{tx+TW/2-3}" y="{y}" width="6" height="18" fill="{glass}" stroke="{ink}" stroke-width=".7"/>')
    # bay window at the tower base
    o.append(f'<rect x="{tx+4}" y="{FL[3]+6}" width="{TW-8}" height="{G-10-FL[3]-6}" fill="{glass}" stroke="{ink}" stroke-width=".8"/>')
    o.append(f'<path d="M{tx+TW/2} {FL[3]+6}V{G-10}" stroke="{ink}" stroke-width=".6"/>')
# central entry pavilion between towers
cx0,cx1=T1+TW+2,T2-2
o.append(f'<rect x="{cx0}" y="{TOP}" width="{cx1-cx0}" height="{G-10-TOP}" fill="url(#b)" stroke="{ink}" stroke-width="1"/>')
# architrave with diamond brick pattern
ay=FL[3]-12
o.append(f'<rect x="{cx0}" y="{ay}" width="{cx1-cx0}" height="10" fill="{stone}" stroke="{ink}" stroke-width=".8"/>')
n=7; step=(cx1-cx0)/n
for i in range(n):
    mx=cx0+step*(i+.5)
    o.append(f'<path d="M{mx-3.5:.1f} {ay+5}L{mx:.1f} {ay+1.5}L{mx+3.5:.1f} {ay+5}L{mx:.1f} {ay+8.5}Z" fill="{brick2}" stroke="{ink}" stroke-width=".5"/>')
# three double doors
dw=(cx1-cx0-16)/3
for i in range(3):
    x=cx0+4+i*(dw+4)
    o.append(f'<rect x="{x:.1f}" y="{FL[3]+4}" width="{dw:.1f}" height="{G-10-FL[3]-4}" fill="{ink}" opacity=".85"/>')
    o.append(f'<path d="M{x+dw/2:.1f} {FL[3]+4}V{G-10}" stroke="{sky}" stroke-width=".7"/>')
# tall windows above the entry
for i in range(3):
    x=cx0+4+i*(dw+4)
    o.append(f'<rect x="{x+2:.1f}" y="{FL[0]+6}" width="{dw-4:.1f}" height="{ay-FL[0]-12}" fill="{glass}" stroke="{ink}" stroke-width=".7"/>')
    for y in (FL[1],FL[2]):
        o.append(f'<path d="M{x+2:.1f} {y}H{x+dw-2:.1f}" stroke="{ink}" stroke-width=".6"/>')
# steps
o.append(f'<rect x="{cx0-4}" y="{G-4}" width="{cx1-cx0+8}" height="4" fill="{stone}" stroke="{ink}" stroke-width=".8"/>')
# a couple of street trees for scale
for tx in (16,344):
    o.append(f'<path d="M{tx} {G}V{G-22}" stroke="{ink}" stroke-width="1.4"/><circle cx="{tx}" cy="{G-30}" r="12" fill="#9DB08E" stroke="{ink}" stroke-width="1"/>')
o.append('</g></svg>')
open('cws-building.svg','w').write('\n'.join(o))
