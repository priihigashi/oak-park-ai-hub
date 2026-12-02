/* Motor dos cards de efeito com textura (179+).
   Stop motion: gráficos andam a 12 quadros/s e "tremem" a cada 2 quadros; o vídeo da pessoa segue liso.
   ?cap=1 congela e expõe window.__ir(t) · ?editar=1 deixa os textos editáveis · ?video=URL troca o vídeo de exemplo · ?cor=#hex troca a cor de destaque */
(function(){
const Q=new URLSearchParams(location.search);
const FPS=12;
const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const E=window.EF={FPS,rnd,
 st:t=>Math.floor(t*FPS)/FPS,
 cl:(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),
 p:(t,a,b)=>E.cl((t-a)/(b-a)),
 ease:x=>1-Math.pow(1-x,3),
 // entrada em stop motion: 4 quadros (pequeno, passa, volta, assenta)
 pop:(t,a)=>t<a?0:[.55,1.16,.94,1][Math.min(Math.floor((t-a)*FPS),3)],
 // queda: entra de cima em 3 quadros e quica
 cai:(t,a,dist=260)=>t<a?null:[-dist,-dist*.35,14,-6,0][Math.min(Math.floor((t-a)*FPS),4)],
 tremor:(t,seed,amt=1)=>{const k=Math.floor(t*FPS/2);return `translate(${((rnd(seed+k)-.5)*3*amt).toFixed(1)}px,${((rnd(seed+k+50)-.5)*3*amt).toFixed(1)}px) rotate(${((rnd(seed+k+99)-.5)*1.4*amt).toFixed(2)}deg)`},
 // texto escrito letra a letra no ritmo do stop motion
 escreve:(el,t,a,porSeg=14)=>{const s=el.dataset.txt??(el.dataset.txt=el.textContent);const n=t<a?0:Math.floor(E.st(t-a)*porSeg);el.textContent=s.slice(0,n)},
 set:(el,{x=0,y=0,r=0,s=1,o=1,seed=0,amt=1,t=0})=>{el.style.opacity=o;el.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${s}) `+E.tremor(t,seed,o?amt:0)},
};
const inicia=()=>{
const svg=`<svg width="0" height="0" style="position:absolute"><filter id="tremido"><feTurbulence id="tremTurb" type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="1"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter></svg>`;
document.body.insertAdjacentHTML('afterbegin',svg);
const palco=document.getElementById('palco');
palco.insertAdjacentHTML('beforeend','<div class="grao"></div>');
if(Q.get('cor'))document.documentElement.style.setProperty('--ac',Q.get('cor'));
if(Q.get('video'))document.querySelectorAll('.pessoa').forEach(p=>{p.insertAdjacentHTML('beforeend',`<video src="${Q.get('video').replace(/"/g,'')}" autoplay muted loop playsinline></video>`)});
if(Q.has('editar'))document.querySelectorAll('[data-ed]').forEach(e=>{e.contentEditable=true;e.addEventListener('input',()=>{e.dataset.txt=e.textContent})});
function ajusta(){const s=Math.min(innerWidth/1080,innerHeight/1920);palco.style.transform=`scale(${s})`;palco.style.left=((innerWidth-1080*s)/2)+'px';palco.style.top=((innerHeight-1920*s)/2)+'px'}
addEventListener('resize',ajusta);ajusta();
const turb=document.getElementById('tremTurb');
// legenda falada no padrão dela: 2 linhas por página, só a palavra atual acende
const leg=document.getElementById('leg');
function legenda(t){if(!leg||!window.FALA)return;const F=window.FALA;let i=-1;F.forEach(([a],k)=>{if(t>=a)i=k});if(i<0){leg.innerHTML='';return}
 const nP=Math.ceil(F.length/7),P=Math.ceil(F.length/nP),ini=Math.floor(i/P)*P,pag=F.slice(ini,ini+P);leg.innerHTML=pag.map(([,w],k)=>`<b class="${ini+k===i?'agora':ini+k<i?'dita':''}">${w}</b>`).join(' ')}
function quadro(t){turb.setAttribute('seed',1+Math.floor(t*FPS/2)%7);const tt=t%window.DUR;window.CENA(tt);legenda(tt)}
if(Q.has('cap')){window.__ir=t=>quadro(t);document.fonts.ready.then(()=>{quadro(Q.has('quadro')?window.DUR-0.05:0);window.__pronto=true})}
else{let t0=null;const laço=n=>{if(t0===null)t0=n;quadro((n-t0)/1000);requestAnimationFrame(laço)};document.fonts.ready.then(()=>requestAnimationFrame(laço))}
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',inicia);else inicia();
})();
