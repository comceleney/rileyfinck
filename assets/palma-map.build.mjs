import fs from 'fs';
import {feature} from 'topojson-client';
import {geoMercator, geoPath, geoBounds} from 'd3-geo';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const countries = feature(topo, topo.objects.countries).features;
const spain = countries.find(f => f.properties.name === 'Spain');
const polys = spain.geometry.coordinates;   // MultiPolygon
const inBox = (p, [x0,y0,x1,y1]) => { const [[a,b],[c,d]] = geoBounds({type:'Polygon',coordinates:p}); return a>=x0 && c<=x1 && b>=y0 && d<=y1; };
const mallorca = {type:'Feature', geometry:{type:'MultiPolygon', coordinates: polys.filter(p=>inBox(p,[2.2,39.05,3.6,40.05]))}};
const iberia = {type:'Feature', geometry:{type:'MultiPolygon', coordinates: polys.filter(p=>{const [[a,b]]=geoBounds({type:'Polygon',coordinates:p}); return a>-10 && b>35;})}};
const pt = countries.find(f=>f.properties.name==='Portugal');
const portugal = {type:'Feature', geometry:{type:'MultiPolygon', coordinates: pt.geometry.coordinates.filter(p=>{const [[a]]=geoBounds({type:'Polygon',coordinates:p}); return a>-10;})}};
const W=360, H=240;
// main: Mallorca
const pm = geoMercator().fitExtent([[128,18],[W-14,H-18]], mallorca);
const path = geoPath(pm).digits(1);
const palma = pm([2.6502, 39.5696]);
// inset: Iberia (Spain + Portugal), top-right
const IW=104, IH=86, IX=12, IY=12;
const pi = geoMercator().fitExtent([[IX+6,IY+6],[IX+IW-6,IY+IH-6]], {type:'FeatureCollection',features:[iberia, portugal]});
const ipath = geoPath(pi).digits(1);
const [[bx0,by0],[bx1,by1]] = [pi([2.25,40.05]), pi([3.55,39.1])];
const r = n => Math.round(n*10)/10;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-labelledby="palma-map-title">
  <title id="palma-map-title">Map of Mallorca, Spain, with Palma marked on the island's southwest coast</title>
  <rect width="${W}" height="${H}" rx="18" fill="#E3EEF0"/>
  <path d="${path(mallorca)}" fill="#EDE2CC" stroke="#2F6B7A" stroke-width="1.2" stroke-linejoin="round"/>
  <circle cx="${r(palma[0])}" cy="${r(palma[1])}" r="9" fill="#F4A582" opacity="0.45"/>
  <circle cx="${r(palma[0])}" cy="${r(palma[1])}" r="5" fill="#1F4E5F" stroke="#FFFFFF" stroke-width="2"/>
  <text x="${r(palma[0]+12)}" y="${r(palma[1]-8)}" font-family="Roboto, system-ui, sans-serif" font-size="14" font-weight="700" fill="#16303A">Palma</text>
  <text x="${r(pm([3.08,39.52])[0])}" y="${r(pm([3.08,39.52])[1])}" font-family="Roboto, system-ui, sans-serif" font-size="10" letter-spacing="1.5" fill="#2F6B7A" text-anchor="middle">MALLORCA</text>
  <text x="${IX}" y="${H-38}" font-family="Roboto, system-ui, sans-serif" font-size="12" font-weight="700" fill="#16303A">Palma, Spain</text>
  <text x="${IX}" y="${H-22}" font-family="Roboto, system-ui, sans-serif" font-size="11" fill="#3E5660">Balearic Islands</text>
  <g>
    <rect x="${IX}" y="${IY}" width="${IW}" height="${IH}" rx="10" fill="#FFFFFF" stroke="#EDE2CC"/>
    <path d="${ipath(iberia)}" fill="#EDE2CC" stroke="#2F6B7A" stroke-width="0.6"/>
    <path d="${ipath(portugal)}" fill="#F6F2EA" stroke="#2F6B7A" stroke-width="0.6"/>
    <rect x="${r(bx0-2)}" y="${r(by0-2)}" width="${r(bx1-bx0+4)}" height="${r(by1-by0+4)}" fill="none" stroke="#B3540F" stroke-width="1.4"/>
    <text x="${IX+IW/2}" y="${IY+IH+14}" font-family="Roboto, system-ui, sans-serif" font-size="10" fill="#3E5660" text-anchor="middle">Spain</text>
  </g>
</svg>`;
fs.writeFileSync('palma-map.svg', svg);
console.log(svg.length, palma);
