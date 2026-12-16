/* Accueil du site : un tour de Spa avec le coach de Pit Box (maquette validée par Pat le 16/12).
   Tracé, vitesses, rapports et pédales : tour de référence GT3 de Pit Box à Spa (data.js).
   Voix : pack du plugin (coach-spa/voix). Le son ne part qu'au clic sur « Voix du coach », à la vitesse ×1. */
(function(){
const D = window.SPA; if(!D || !document.getElementById('cs-map')) return;
const P = D.pts, N = P.length, L = D.lap;
// Bulles des virages (conseils) et messages radio entre les virages. Distances sur le tour (m), voix du pack du plugin.
const COACH = [   // d : où le coach commence à parler (m), calé pour finir avant le freinage
  {c:'La Source',   d:6720, next:true, t:'Retarde ton freinage de 10 mètres.', v:['vn_la_source','ph_retarde_freinage','nb_10','u_metres']},
  {c:'Raidillon',   d:760,  t:'Ça passe à fond. Évite le vibreur à la sortie.', v:['vn_raidillon','ph70_ca_passe_a_fond','tr2_evite_le_vibreur_a_la_sortie']},
  {c:'Les Combes',  d:1845, t:'Essaie de porter 5 km/h de plus à la corde.', v:['vn_les_combes','ph_essaie_porter','nb_05','ph_kmh_corde']},
  {c:'Rivage',      d:2575, t:'Passe en deuxième. Sois patient sur les gaz.', v:['vn_rivage','ph70_passe_en_2','tr2_sois_patient_sur_les_gaz']},
  {c:'Pouhon',      d:3360, t:'Passe en quatrième. Plonge plus tôt.', v:['vn_pouhon','ph70_passe_en_4','ph70_plonge_plus_tot']},
  {c:'Campus',      d:4560, t:'15 mètres plus tôt sur les gaz.', v:['vn_campus','nb_15','ph_gaz_plus_tot']},
  {c:'Stavelot',    d:4855, t:'Utilise toute la piste en sortie.', v:['vn_stavelot','tr2_utilise_toute_la_piste_en_sortie']},
  {c:'Blanchimont', d:5810, t:'Plus doux au volant.', v:['vn_blanchimont','ph70_plus_doux_au_volant']},
  {c:'Arrêt de bus',d:6100, t:'Tu es trop loin de la corde. Monte sur le vibreur à la corde.', v:['vn_arret_de_bus','ph70_trop_loin_corde','tr2_monte_vibreur']},
];
const INFO = [
  {d:430,  who:'Coach', t:'Pneus à température, tu peux attaquer.', v:['tr2_pneus_a_temperature_tu_peux_attaquer']},
  {d:1150, who:'Coach', t:'Prochain objectif : 2 minutes 20 secondes 2.', v:['tr3_prochain_objectif','nb_02','u_minutes','nb_20','u_secondes','nb_02']},
  {d:1450, who:'Coach', t:'Premier secteur, 2 dixièmes sous la référence.', v:['tr2_premier_secteur','nb_02','u_dixiemes','tr2_sous_la_reference'], sec:['s1','−0,2']},
  {d:3850, who:'Ingénieur', t:"Il te reste de l'essence pour 12 tours.", v:['pc_essence_pour','nb_12','u_tours']},
  {d:5150, who:'Coach', t:'Deuxième secteur, 1 dixième sous la référence.', v:['tr2_deuxieme_secteur','nb_01','u_dixieme','tr2_sous_la_reference'], sec:['s2','−0,1']},
  {d:5500, who:'Ingénieur', t:'Pneus avant à 85 degrés.', v:['pc_pneus_avant_a','nb_85','u_degres']},
  {d:6900, who:'Coach', t:'Tour de référence battu !', v:['tr2_tour_de_reference_battu'], sec:['s3','−0,1'], last:true},
];
const corners = D.corners.map((c,i) => ({...c, n:i+1}));
COACH.forEach(m => { m.corner = corners.find(x => x.name===m.c); m.who = 'Coach'; });
const MSGS = [...COACH, ...INFO.map(m => ({...m, c:m.who, info:true}))].sort((a,b) => a.d-b.d);
// --- géométrie ---
const $=id=>document.getElementById('cs-'+id);
const svg = $('map'), card = $('mapcard');
// Rotation qui fait remplir le cadre au tracé (sans miroir : le sens du tour reste le bon).
const W=1600, H=1100, pad=90;
const rot = (p,a) => [p[1]*Math.cos(a)+p[2]*Math.sin(a), p[1]*Math.sin(a)-p[2]*Math.cos(a)];
function box(a){ let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9; for(const p of P){ const [x,y]=rot(p,a); x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y); } return {x0,x1,y0,y1,s:Math.min((W-2*pad)/(x1-x0),(H-2*pad)/(y1-y0))}; }
let ANG=0, B=box(0); for(let a=0;a<Math.PI*2;a+=Math.PI/90){ const b=box(a); if(b.s>B.s*1.0001){ B=b; ANG=a; } }
const sc=B.s, ox=(W-(B.x1-B.x0)*sc)/2, oy=(H-(B.y1-B.y0)*sc)/2;
const XY = p => { const [x,y]=rot(p,ANG); return [ox+(x-B.x0)*sc, oy+(y-B.y0)*sc]; };
const at = d => { let lo=0,hi=N-1; while(lo<hi){ const m=(lo+hi+1)>>1; if(P[m][0]<=d) lo=m; else hi=m-1; } return lo; };
svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
const pts = P.map(p => XY(p).map(v=>v.toFixed(1)).join(',')).join(' ');
const ns='http://www.w3.org/2000/svg', el=(t,a,parent=svg)=>{ const e=document.createElementNS(ns,t); for(const k in a) e.setAttribute(k,a[k]); parent.appendChild(e); return e; };
el('defs',{}).innerHTML = `<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>`;
el('polyline',{points:pts,fill:'none',stroke:'#232835','stroke-width':26,'stroke-linejoin':'round','stroke-linecap':'round'});
el('polyline',{points:pts,fill:'none',stroke:'#3A4152','stroke-width':12,'stroke-linejoin':'round','stroke-linecap':'round'});
const trailG = el('polyline',{fill:'none',stroke:'#FD1424','stroke-width':16,opacity:.35,filter:'url(#glow)','stroke-linejoin':'round','stroke-linecap':'round'});
const trail = el('polyline',{fill:'none',stroke:'#FD1424','stroke-width':7,'stroke-linejoin':'round','stroke-linecap':'round'});
// ligne de départ
{ const [a,b]=XY(P[0]), [c,d]=XY(P[4]), l=Math.hypot(c-a,d-b)||1, ux=-(d-b)/l*26, uy=(c-a)/l*26; el('line',{x1:a-ux,y1:b-uy,x2:a+ux,y2:b+uy,stroke:'#fff','stroke-width':6}); }
// pastilles : poussées un peu vers l'extérieur du virage pour ne pas cacher le tracé
const cx0=W/2, cy0=H/2;
corners.forEach(c => { const [x,y]=XY(P[at(c.d)]); const dx=x-cx0, dy=y-cy0, l=Math.hypot(dx,dy)||1; c.x=x+dx/l*34; c.y=y+dy/l*34;
  c.g = el('g',{}); c.circ = el('circle',{cx:c.x,cy:c.y,r:20,fill:'#1E2330',stroke:'#59606B','stroke-width':3},c.g);
  el('text',{x:c.x,y:c.y+1,fill:'#fff','font-size':20,'font-weight':700,'text-anchor':'middle','dominant-baseline':'central','font-family':'Segoe UI,sans-serif'},c.g).textContent=c.n; });
const car = el('g',{}); el('circle',{r:26,fill:'#FD1424',opacity:.35,filter:'url(#glow)'},car); el('circle',{r:13,fill:'#fff',stroke:'#FD1424','stroke-width':6},car);
// bulles
const bubbles = COACH.map(m => { const b=document.createElement('div'); b.className='cs-bubble'; b.innerHTML=`<b>${m.c}</b><span>${m.t}</span>`; card.appendChild(b); m.el=b; return b; });
function placeBubbles(){ const r=svg.getBoundingClientRect(), k=Math.min(r.width/W,r.height/H), offx=(r.width-W*k)/2, offy=(r.height-H*k)/2;
  COACH.forEach(m => { const x=offx+m.corner.x*k, half=Math.min(125, m.el.offsetWidth/2+4); m.el.style.left=Math.max(half, Math.min(r.width-half, x))+'px'; m.el.style.setProperty('--ax', (x-Math.max(half, Math.min(r.width-half, x)))+'px'); const yy=offy+m.corner.y*k, below = yy-18*k - m.el.offsetHeight - 26 < 0; m.el.classList.toggle('below', below); m.el.style.top=(below ? yy+18*k : yy-18*k)+'px'; }); }
addEventListener('resize', placeBubbles); placeBubbles();
// bande du bas : vitesse avec pastilles
const strip = $('strip'), SW=1400, SH=110; strip.setAttribute('viewBox',`0 0 ${SW} ${SH}`);
const sx=d=>d/D.len*SW, sy=v=>SH-8-(v/270)*(SH-44);
el('polyline',{points:P.map(p=>`${sx(p[0]).toFixed(1)},${sy(p[3]).toFixed(1)}`).join(' '),fill:'none',stroke:'#3A4152','stroke-width':2},strip);
const sDone = el('polyline',{fill:'none',stroke:'#FD1424','stroke-width':2.5},strip);
corners.forEach(c => { el('line',{x1:sx(c.d),x2:sx(c.d),y1:26,y2:SH,stroke:'#AEB7C7','stroke-opacity':.2,'stroke-dasharray':'3 4'},strip);
  c.sc = el('circle',{cx:sx(c.d),cy:13,r:10,fill:'#1E2330',stroke:'#59606B','stroke-width':1.5},strip);
  el('text',{x:sx(c.d),y:14,fill:'#fff','font-size':11,'font-weight':700,'text-anchor':'middle','dominant-baseline':'central','font-family':'Segoe UI,sans-serif'},strip).textContent=c.n; });
const sCur = el('line',{y1:24,y2:SH,stroke:'#fff','stroke-width':1.5},strip);
// --- lecture ---
let t=L-9, out=true, speed=1, playing=true, visible=false, last=null, sound=false, said=new Set(), queue=Promise.resolve();
const fmt=s=>`${Math.floor(s/60)}:${(s%60).toFixed(3).padStart(6,'0')}`;
function idxAtT(t){ let lo=0,hi=N-1; while(lo<hi){ const m=(lo+hi+1)>>1; if(P[m][7]<=t) lo=m; else hi=m-1; } return lo; }
function say(m){ if(m.el){ m.el.classList.add('show'); setTimeout(()=>m.el.classList.remove('show'), 4200/Math.sqrt(speed)); }
  if(m.sec){ const e=$(m.sec[0]); e.textContent=m.sec[1]; e.className='ok'; }
  const li=document.createElement('li'); if(m.info) li.className='info'; li.innerHTML=`<b>${m.info ? m.who : m.c}</b>${m.t}`; const f=$('feed'); f.appendChild(li); while(f.children.length>5) f.firstChild.remove();
  if(sound && speed===1) queue = queue.then(()=>m.v.reduce((q,k)=>q.then(()=>new Promise(r=>{ const a=new Audio('coach-spa/voix/'+k+'.wav'); a.onended=r; a.onerror=r; a.play().catch(r); })), Promise.resolve())); }
function frame(ts){
  if(playing && visible && last!=null) t += Math.min(.1,(ts-last)/1000)*speed; last=ts;
  if(t>=L){ t=0; said.clear(); out=false; }
  const i=idxAtT(t), p=P[i], d=p[0];
  const [x,y]=XY(p); car.setAttribute('transform',`translate(${x},${y})`);
  const done = P.slice(Math.max(0,i-60),i+1).map(q=>XY(q).join(',')).join(' '); trail.setAttribute('points',done); trailG.setAttribute('points',done);
  sDone.setAttribute('points',P.slice(0,i+1).filter((_,k)=>k%2===0||k===i).map(q=>`${sx(q[0]).toFixed(1)},${sy(q[3]).toFixed(1)}`).join(' '));
  sCur.setAttribute('x1',sx(d)); sCur.setAttribute('x2',sx(d));
  let cur=null; corners.forEach(c=>{ const on = d>=c.d-170 && d<=c.d+90; if(on) cur=c;
    c.circ.setAttribute('fill', on?'#FD1424':d>c.d?'#2A303E':'#1E2330'); c.circ.setAttribute('stroke', on?'#FF8A96':'#59606B'); c.circ.setAttribute('r', on?24:20);
    c.sc.setAttribute('fill', on?'#FD1424':'#1E2330'); });
  $('cn').textContent = cur ? `${cur.n} · ${cur.name}` : ' ';
  $('spd').firstChild.nodeValue = p[3]; $('gr').textContent = p[6]; $('chr').textContent = out ? 'Tour de sortie' : fmt(t);
  $('thr').style.width = p[4]+'%'; $('brk').style.width = p[5]+'%';
  for(const m of MSGS) if(!said.has(m) && d>=m.d && d<m.d+400){ said.add(m); if(out && !m.next && !m.last) continue; if(out && m.last){ say({c:'Coach', who:'Coach', info:true, t:'Tour lancé, on attaque.', v:['coach_attaque']}); continue; } say(m); }
  requestAnimationFrame(frame);
}
new IntersectionObserver(es => { visible = es[0].isIntersecting; if(!visible){ last=null; if(sound){ sound=false; $('snd').classList.remove('on'); $('snd').textContent='🔈 Voix du coach'; } } }, {threshold:.25}).observe(card);
requestAnimationFrame(frame);
$('play').onclick=()=>{ playing=!playing; $('play').textContent = playing?'❚❚ Pause':'▶ Lecture'; };
document.querySelectorAll('#coach-spa [data-sp]').forEach(b=>b.onclick=()=>{ speed=+b.dataset.sp; document.querySelectorAll('#coach-spa [data-sp]').forEach(x=>x.classList.toggle('on',x===b)); });
$('snd').onclick=()=>{ sound=!sound; $('snd').classList.toggle('on',sound); $('snd').textContent = sound?'🔊 Voix du coach':'🔈 Voix du coach'; };
})();
