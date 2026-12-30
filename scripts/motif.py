import datetime, json, random, urllib.request, pathlib
user="farhan-sadiq-17"
today=datetime.date.today()
seed=int(today.strftime("%Y%m%d"))
try:
 req=urllib.request.Request(f"https://api.github.com/users/{user}/events/public?per_page=100",headers={"User-Agent":"rug-profile"})
 events=json.load(urllib.request.urlopen(req,timeout=20))
 activity=len(events)
except Exception:
 activity=17
rng=random.Random(seed+activity)
cols=['#0f3d3e','#c0392b','#e67e22','#f1c40f','#16a085','#7d3c98']
W,H=1200,520
p=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<rect width="1200" height="520" fill="#f7ead1"/>']
for x in range(0,1200,60):
 for y in (28,492):
  p.append(f'<path d="M{x+30} {y-18} L{x+52} {y} L{x+30} {y+18} L{x+8} {y}" fill="{cols[(x//60+seed)%6]}"><animate attributeName="opacity" values="1;.55;1" dur="{2+(x//60)%3}s" repeatCount="indefinite"/></path>')
for y in range(60,480,60):
 for x in (28,1172):
  p.append(f'<path d="M{x} {y} L{x+18} {y+22} L{x} {y+44} L{x-18} {y+22}" fill="{cols[(y//60+seed)%6]}"/>')
p.append('<rect x="70" y="70" width="1060" height="380" fill="#fff8e7" stroke="#0f3d3e" stroke-width="4"/>')
for r in range(7):
 for c in range(26):
  v=rng.random(); col='#dfe8dd' if v<.3 else '#9fd3a8' if v<.58 else '#3aa655' if v<.85 else '#14532d'
  p.append(f'<rect x="{150+c*35}" y="{330+r*15}" width="30" height="11" rx="3" fill="{col}"/>')
p.append('<text x="600" y="155" text-anchor="middle" font-family="Georgia,serif" font-size="72" font-weight="bold" fill="#0f3d3e">Farhan Sadiq</text>')
p.append('<text x="600" y="205" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#c0392b">CS student. Fun ideas, useful things.</text>')
p.append('<text x="600" y="255" text-anchor="middle" font-family="Georgia,serif" font-size="25" fill="#333">Ki Korbo  ·  Ojuhater Baksho  ·  Screen-e Baji  ·  Video Editing Kits</text>')
p.append(f'<text x="600" y="300" text-anchor="middle" font-family="Georgia,serif" font-size="22" fill="#666">Jamdani motif of {today.isoformat()}, woven from {activity} recent GitHub moments</text>')
p.append('</svg>')
pathlib.Path('header.svg').write_text(''.join(p))
print(today,activity)
