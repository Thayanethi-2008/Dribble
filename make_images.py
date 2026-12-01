import math
from pathlib import Path

out = Path(__file__).resolve().parent / "clone" / "static" / "clone" / "shots"
out.mkdir(parents=True, exist_ok=True)
R = lambda x,y,w,h,f,r=0: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
C = lambda x,y,r,f: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
P = lambda p,f: f'<polygon points="{p}" fill="{f}"/>'
a = []
a.append(R(0,0,400,300,'#ffd6a5')+C(270,120,55,'#ff7b54')+P('0,300 130,110 260,300','#6a4c93')+P('120,300 280,150 400,280 400,300','#3d315b'))
s = R(0,0,400,300,'#bfe8e2')+R(40,35,320,230,'#fff',8)+R(40,35,70,230,'#264653',8)
s += ''.join(R(55,60+i*28,40,8,'#8ab',4) for i in range(5))
s += ''.join(R(125+i*77,55,65,45,c,5) for i,c in enumerate(['#2a9d8f','#e9c46a','#e76f51']))
s += ''.join(R(130+i*28,245-h,18,h,'#2a9d8f',3) for i,h in enumerate([50,80,65,110,90,125,70,100]))
a.append(s)
s = R(0,0,400,300,'#14103a')+C(300,70,35,'#f72585')
for i,h in enumerate([130,190,100,220,150,180,120]):
    x=15+i*55; s+=R(x,300-h,45,h,'#3a0ca3')
    s+=''.join(R(x+8+c*18,300-h+12+r*25,10,10,'#4cc9f0') for c in range(2) for r in range(h//28))
a.append(s)
a.append(R(0,0,400,300,'#eee3d6')+R(130,25,140,250,'#fff',20)+C(200,115,48,'#d9b99b')+C(200,115,34,'#6f4e37')+R(155,185,90,12,'#333',6)+R(165,207,70,8,'#bbb',4)+R(150,232,100,26,'#6f4e37',13))
cols=['#e63946','#f4a261','#2a9d8f','#1d3557']
s=R(0,0,400,300,'#f1faee')
for r in range(3):
    for c in range(4):
        x,y,f=c*100,r*100,cols[(r+c)%4]
        s+= C(x+50,y+50,40,f) if (r+c)%2 else P(f'{x},{y+100} {x+100},{y+100} {x+100},{y}',f)
a.append(s)
s=R(0,0,400,300,'#dfe7fd')+R(50,30,300,240,'#fff',10)+R(70,48,110,14,'#333',7)
for i,c in enumerate(['#ef476f','#06d6a0','#118ab2','#ffd166']):
    y=85+i*44; s+=R(70,y,260,34,'#f5f6fa',6)+C(90,y+17,8,c)+R(110,y+8,130,7,'#555',3)+R(110,y+21,80,5,'#bbb',2)
a.append(s)
s=R(0,0,400,300,'#ef5d8f')+''.join(C((i*97)%400,(i*53)%300,3,'#fff') for i in range(24))
s+='<g transform="rotate(35 200 150)">'+P('170,200 135,235 170,230','#ffd166')+P('230,200 265,235 230,230','#ffd166')+'<path d="M200 40 Q250 100 232 220 H168 Q150 100 200 40Z" fill="#fff"/>'+C(200,125,22,'#4361ee')+P('180,225 200,285 220,225','#ff9f1c')+'</g>'
a.append(s)
s=R(0,0,400,300,'#fbf7ef')
for cx,cy in [(100,75),(300,75),(200,150),(100,225),(300,225)]:
    for k in range(8):
        t=k*math.pi/4; s+=C(round(cx+32*math.cos(t),1),round(cy+32*math.sin(t),1),15,'#e76f51' if k%2 else '#2a9d8f')
    s+=C(cx,cy,18,'#f4c542')
a.append(s)
for i, body in enumerate(a, 1):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300">{body}</svg>'
    (out / f"shot{i}.svg").write_text(svg, encoding="utf-8")
    print("Created shot", i)