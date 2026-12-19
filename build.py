"""Gera index.html (pagina autonoma para Vercel) a partir de src/Main.dc.html."""
import re
src=open('src/Main.dc.html',encoding='utf-8').read()
body=src[src.index('<div style="position:relative;overflow:hidden'):src.index('</x-dc>')]
# troca o bloco sc-for dos cards por um container
s=body.index('<div style="display:grid;grid-template-columns:repeat(auto-fit')
e=body.index('<div style="background:#0A2A6B;color:#C9D9FA')
body=body[:s]+'<div id="grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,600px),1fr));gap:24px;align-items:start"></div>\n\n'+body[e:]
script=src[src.index('class Component extends DCLogic'):src.index('</script>',src.index('data-dc-script'))]
esc=lambda t:t
tpl='''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Scout Hub: tops de scouting</title>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>body{margin:0}button{font-family:'Inter',sans-serif}button:hover{filter:brightness(1.06)}</style>
</head>
<body>
'''+body+'''
<script>
class DCLogic{constructor(){this.state={}}setState(s){this.state=Object.assign({},this.state,s);draw()}}
'''+script+'''
const app=new Component();
function card(c){
const chips=c.hasChips?'<div style="display:flex;flex-wrap:wrap;gap:6px"></div>':'';
const rows=c.rows.map(r=>`<div style="display:grid;grid-template-columns:30px minmax(0,1fr) auto 62px;gap:12px;align-items:center;background:#F6F9FF;border-radius:14px;padding:9px 12px"><div style="font-family:'Oswald',sans-serif;font-size:20px;font-weight:600;color:#5C7AB5;text-align:center">${r.rank}</div><div style="display:flex;flex-direction:column;gap:2px;min-width:0"><div style="display:flex;align-items:center;gap:8px;min-width:0"><span style="font-size:20px;line-height:1">${r.flag}</span><span style="font-size:15px;font-weight:700;color:#0A2A6B">${r.name}</span><span style="flex:none;background:#0A2A6B;color:#fff;border-radius:6px;padding:2px 7px;font-size:11px;font-weight:700">${r.pos}</span></div><div style="font-size:12px;color:#4A6396">${r.club}</div></div><div style="font-size:12px;line-height:1.4;color:#24427F;text-align:right">${r.m1}<br>${r.m2}</div><div style="background:${r.bg};color:${r.fg};border-radius:10px;height:36px;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700">${r.pill}</div></div>`).join('');
const el=document.createElement('section');
el.style.cssText='background:rgba(255,255,255,0.94);border:1px solid #BFD6F6;border-radius:22px;padding:22px 22px 20px;box-shadow:0 6px 18px rgba(20,70,160,0.12);display:flex;flex-direction:column;gap:14px';
el.innerHTML=`<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px"><div style="display:flex;flex-direction:column;gap:3px;min-width:0"><h2 style="margin:0;font-family:'Oswald',sans-serif;font-size:24px;font-weight:600;letter-spacing:1px;text-transform:uppercase;color:#0A2A6B">${c.title}</h2><div style="font-size:12px;line-height:1.45;color:#4A6396">${c.sub}</div></div><div style="flex:none;background:#E6F0FF;color:#1D5BD8;border-radius:999px;padding:4px 12px;font-size:12px;font-weight:700">${c.tag}</div></div>`;
if(c.hasChips){const w=document.createElement('div');w.style.cssText='display:flex;flex-wrap:wrap;gap:6px';c.chips.forEach(p=>{const b=document.createElement('button');b.textContent=p.label;b.style.cssText=`min-height:36px;background:${p.bg};color:${p.fg};border:0;border-radius:999px;padding:0 14px;font-size:12px;font-weight:700;cursor:pointer`;b.onclick=p.pick;w.appendChild(b)});el.appendChild(w)}
const list=document.createElement('div');list.style.cssText='display:flex;flex-direction:column;gap:8px';list.innerHTML=rows;el.appendChild(list);
if(c.canExpand){const b=document.createElement('button');b.textContent=c.btn;b.style.cssText='align-self:flex-start;min-height:44px;background:#1D5BD8;color:#fff;border:0;border-radius:12px;padding:0 20px;font-size:14px;font-weight:700;cursor:pointer';b.onclick=c.toggle;el.appendChild(b)}
return el}
function draw(){const g=document.getElementById('grid');g.innerHTML='';app.renderVals().cards.forEach(c=>g.appendChild(card(c)))}
draw();
</script>
</body>
</html>
'''
open('index.html','w',encoding='utf-8').write(tpl)
print(len(tpl))
