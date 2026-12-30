const G=JSON.parse(document.getElementById('D').textContent),$=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
let st=0;
function draw(){const s=G.scene,p=s.steps[st];
 $('aL').textContent=s.left;$('aR').textContent=s.right;
 $('aF').innerHTML=`<div class="ar ${p[1]}">${p[1]==='l'?'← ':''}${E(p[2])}${p[1]==='l'?'':' →'}</div>`;
 $('aT').innerHTML=s.steps.slice(0,st+1).map((x,i)=>`<div class="row ${i===st?x[5]:''}"><div class="k">${E(x[3])}</div><div class="v">${E(x[4])}</div></div>`).join('');
 $('aCap').innerHTML=`<b>Step ${st+1} of ${s.steps.length}.</b> ${E(p[0])}`;
 $('aDots').innerHTML=s.steps.map((_,i)=>`<i class="${i<=st?'on':''}"></i>`).join('');
 $('back').disabled=st===0;$('next').disabled=st===s.steps.length-1}
$('next').onclick=()=>{if(st<G.scene.steps.length-1){st++;draw()}};$('back').onclick=()=>{if(st>0){st--;draw()}};$('replay').onclick=()=>{st=0;draw()};draw();
const KC=['#c2571a','#0b6f80','#a3267a'];
$('quiz').innerHTML=G.Q.map((q,i)=>`<div class="qc" style="--c:#6a35c9"><h3>${E(q[0])}</h3><div class="o">${q[1].map((o,j)=>`<button data-q="${i}" data-o="${j}" style="--k:${KC[j]}"><i>${'ABC'[j]}</i><span>${E(o)}</span></button>`).join('')}</div><p id="a${i}" aria-live="polite">Pick one.</p></div>`).join('');
$('quiz').onclick=e=>{const b=e.target.closest('button');if(!b)return;const q=G.Q[+b.dataset.q],ok=+b.dataset.o===q[2];b.className=ok?'yes':'no';$('a'+b.dataset.q).innerHTML=ok?`<b>Right.</b> ${E(q[3])}`:'Not this one. Try again.'};
$('hidew').onclick=e=>{const h=$('fam').classList.toggle('hide');e.target.setAttribute('aria-pressed',h);e.target.textContent=h?'Show all meanings':'Hide meanings and test me';$('fam').querySelectorAll('.see').forEach(x=>x.classList.remove('see'))};
$('fam').onclick=e=>{const b=e.target.closest('button');if(b)b.classList.toggle('see')};
