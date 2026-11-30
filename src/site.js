(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
document.documentElement.classList.add('js');
/* intro: once per session, skippable */
const intro=$('.intro');
function go(){document.body.classList.add('go')}
if(intro){
  if(RM||sessionStorage.getItem('ksr-intro')){intro.remove();go()}
  else{sessionStorage.setItem('ksr-intro','1');intro.hidden=false;let done=false;
    const end=()=>{if(done)return;done=true;intro.classList.add('bye');go();setTimeout(()=>intro.remove(),600);removeEventListener('keydown',end)};
    intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2200)}
}else go();
/* scroll meter + mobile bar */
const mbar=$('.mbar');
const onS=()=>{const h=document.documentElement;const p=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);h.style.setProperty('--sp',p.toFixed(4));if(mbar)mbar.classList.toggle('show',h.scrollTop>420)};
addEventListener('scroll',onS,{passive:true});onS();
/* nav */
const bg=$('.burger'),mn=$('#mnav');
if(bg)bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',String(!o));mn.hidden=o;bg.setAttribute('aria-label',o?'Open menu':'Close menu')});
addEventListener('keydown',e=>{if(e.key==='Escape'&&bg&&bg.getAttribute('aria-expanded')==='true'){bg.click();bg.focus()}});
/* demo pill */
const dm=$('.demo');if(dm){if(sessionStorage.getItem('ksr-demo'))dm.remove();else $('button',dm).addEventListener('click',()=>{sessionStorage.setItem('ksr-demo','1');dm.remove()})}
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target._on)e.target._on()}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
$$('[data-rv],.sh,.ysign').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* live status (America/New_York) */
const HRS={1:[8,17],2:[8,17],3:[8,17],4:[8,17],5:[8,17]};const DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function nyNow(){const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>f.find(x=>x.type===t).value;return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:(+g('hour')%24)*60+(+g('minute'))}}
function upd(){const n=nyNow();const h=HRS[n.d];let open=false,txt;
  if(h&&n.m>=h[0]*60&&n.m<h[1]*60){open=true;txt='Office open now · until 5 PM'}
  else{let d=n.d,k=0;if(h&&n.m<h[0]*60){txt='Office opens today at 8 AM'}else{do{d=(d+1)%7;k++}while(!HRS[d]);txt='Office closed · opens '+(k===1?'tomorrow':DN[d])+' at 8 AM'}}
  $$('[data-status]').forEach(s=>{s.classList.toggle('open',open);s.classList.toggle('closed',!open);$('b',s).textContent=txt});
  $$('li[data-day]').forEach(li=>li.classList.toggle('today',li.dataset.day===DN[n.d]))}
upd();setInterval(upd,60000);
/* gable frame carousel with shingle wipe */
$$('[data-gf]').forEach(gf=>{const sl=$$('.gs',gf);if(sl.length<2)return;const wipe=$('.wipe',gf),n=$('.gf-n',gf),cap=$('.gf-cap',gf);let i=0,busy=false,t,stopped=false;
  const show=j=>{if(busy)return;j=(j+sl.length)%sl.length;if(j===i)return;busy=true;const im=$('img',sl[j]);im.loading='eager';
    const swap=()=>{sl[i].classList.remove('on');sl[j].classList.add('on');i=j;if(n)n.textContent=(i+1)+' / '+sl.length;if(cap)cap.textContent=sl[i].dataset.cap};
    if(RM){swap();busy=false;return}
    wipe.classList.remove('out');wipe.classList.add('cover');setTimeout(()=>{swap();wipe.classList.add('out');wipe.classList.remove('cover');setTimeout(()=>{wipe.classList.remove('out');busy=false},750)},720)};
  const next=()=>show(i+1);
  $('.gf-next',gf)?.addEventListener('click',()=>{stopped=true;show(i+1)});$('.gf-prev',gf)?.addEventListener('click',()=>{stopped=true;show(i-1)});
  setTimeout(()=>sl.forEach(s=>$('img',s).loading='eager'),1500);
  if(!RM){let vis=true,hov=false;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(gf);gf.addEventListener('mouseenter',()=>hov=true);gf.addEventListener('mouseleave',()=>hov=false);gf.addEventListener('focusin',()=>hov=true);gf.addEventListener('focusout',()=>hov=false);
    t=setInterval(()=>{if(!stopped&&vis&&!hov&&!document.hidden)next()},5600)}
});
/* roof builder */
$$('[data-rb]').forEach(rb=>{const tabs=$$('.rb-tab',rb),ps=$$('.rb-p',rb),ly=$$('.ly',rb),rg=$('.rb-range',rb);let cur=0,auto=!RM,inter=false;
  const set=(k,focus)=>{k=Math.max(0,Math.min(tabs.length-1,k));cur=k;
    tabs.forEach((t,j)=>{t.setAttribute('aria-selected',String(j===k));t.tabIndex=j===k?0:-1;t.classList.toggle('done',j<k)});
    ps.forEach((p,j)=>{p.hidden=j!==k;if(j===k)$$('img',p).forEach(im=>im.loading='eager')});
    ly.forEach(g=>{const on=+g.dataset.on,off=g.dataset.off?+g.dataset.off:99,only=g.dataset.only;g.classList.toggle('on',only?k===on:(k>=on&&k<off))});
    rg.value=k;if(focus)tabs[k].focus()};
  const user=()=>{inter=true};
  tabs.forEach((t,j)=>{t.addEventListener('click',()=>{user();set(j)});t.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(m){e.preventDefault();user();set(cur+m,true)}else if(e.key==='Home'){e.preventDefault();user();set(0,true)}else if(e.key==='End'){e.preventDefault();user();set(tabs.length-1,true)}})});
  rg.addEventListener('input',()=>{user();set(+rg.value)});
  $('.rb-prev',rb).addEventListener('click',()=>{user();set(cur-1)});$('.rb-next',rb).addEventListener('click',()=>{user();set(cur+1)});
  set(0);
  if(auto){let vis=false;new IntersectionObserver(e=>vis=e[0].isIntersecting,{threshold:.35}).observe(rb);
    const tick=setInterval(()=>{if(inter){clearInterval(tick);return}if(vis&&!document.hidden){if(cur<tabs.length-1)set(cur+1);else{clearInterval(tick)}}},2600)}
});
/* odometer */
$$('.tape').forEach(tp=>{const run=()=>$$('.dg',tp).forEach((d,k)=>{const r=$('.reel',d);if(RM){r.style.transform=`translateY(-${d.dataset.d}em)`;return}r.style.transitionDelay=(k*120)+'ms';r.style.transform=`translateY(-${d.dataset.d}em)`});
  if(RM)run();else tp._on=run;});
/* home review strip pause is native scroll; gallery */
const fch=$$('.fchip'),gi=$$('.gi');
fch.forEach(b=>b.addEventListener('click',()=>{fch.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));const f=b.dataset.f;gi.forEach(g=>g.hidden=!(f==='all'||g.dataset.c===f))}));
const lb=$('.tlb');if(lb){const im=$('img',lb),cp=$('figcaption',lb);let list=[],k=0,last;
  const open=j=>{k=(j+list.length)%list.length;const src=$('img',list[k]);im.src=src.currentSrc||src.src;im.alt=src.alt;cp.textContent=src.alt};
  gi.forEach(g=>$('.gi-b',g).addEventListener('click',e=>{last=e.currentTarget;list=gi.filter(x=>!x.hidden);open(list.indexOf(g));lb.hidden=false;$('.tlb-x',lb).focus();document.body.style.overflow='hidden'}));
  const close=()=>{lb.hidden=true;im.removeAttribute('src');document.body.style.overflow='';last&&last.focus()};
  $('.tlb-x',lb).addEventListener('click',close);$('.tlb-p',lb).addEventListener('click',()=>open(k-1));$('.tlb-n',lb).addEventListener('click',()=>open(k+1));
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)open(k+(dx<0?1:-1));sx=null});
  addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')open(k+1);if(e.key==='ArrowLeft')open(k-1);
    if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}})}
/* roof check tool */
const rc=$('form.rc');if(rc){const out=$('.rc-sum',rc),mail=$('.rc-mail',rc);
  const build=()=>{const iss=$$('input[name=issue]:checked',rc).map(x=>x.value);const v=n=>rc.elements[n].value.trim();
    if(!iss.length&&!v('msg')){out.textContent='Pick at least one item above.';mail.href='mailto:keithsternroofing@yahoo.com?subject='+encodeURIComponent('Roof check request');return}
    let t='Roof check request\n';if(iss.length)t+='Seeing: '+iss.join('; ')+'\n';if(v('town'))t+='Where: '+v('town')+'\n';t+='Timing: '+v('when')+'\n';if(v('msg'))t+='Notes: '+v('msg')+'\n';if(v('name'))t+='Name: '+v('name')+'\n';if(v('phone'))t+='Phone: '+v('phone')+'\n';
    out.textContent=t;mail.href='mailto:keithsternroofing@yahoo.com?subject='+encodeURIComponent('Roof check request'+(v('town')?' – '+v('town'):''))+'&body='+encodeURIComponent(t)};
  rc._build=build;rc.addEventListener('input',build);rc.addEventListener('change',build);rc.addEventListener('submit',e=>e.preventDefault());build()}
/* easter egg: press M for the magnet sweep */
addEventListener('keydown',e=>{if(e.key!=='m'&&e.key!=='M')return;const tg=e.target;if(tg&&(tg.isContentEditable||/INPUT|TEXTAREA|SELECT/.test(tg.tagName)))return;if($('.egg-badge'))return;
  const b=document.createElement('div');b.className='egg-badge';b.textContent='Yard swept for nails ✓';
  if(!RM){const eg=document.createElement('div');eg.className='egg';eg.setAttribute('aria-hidden','true');
    for(let i=0;i<26;i++){const n=document.createElement('i');n.className='en';n.style.left=(3+Math.random()*94)+'%';n.style.transform=`rotate(${Math.random()*180}deg)`;n.style.bottom=(10+Math.random()*30)+'px';eg.appendChild(n)}
    const mg=document.createElement('div');mg.className='mg';mg.innerHTML='<svg viewBox="0 0 48 48"><path d="M10 8h9v16a5 5 0 0 0 10 0V8h9v16a14 14 0 0 1-28 0z" fill="currentColor"/><path d="M10 8h9v6h-9zM29 8h9v6h-9z" fill="#fff"/></svg>';eg.appendChild(mg);document.body.appendChild(eg);
    const W=innerWidth;const st=performance.now();const nails=$$('.en',eg);
    const step=t=>{const p=Math.min(1,(t-st)/2200);const x=-80+(W+160)*(p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2);nails.forEach(n=>{if(!n._g&&n.getBoundingClientRect().left<x+40){n._g=1;n.style.transition='all .3s';n.style.opacity='0';n.style.transform+=' translateY(-30px)'}});if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step);
    setTimeout(()=>eg.remove(),2600);setTimeout(()=>document.body.appendChild(b),1700)}else document.body.appendChild(b);
  setTimeout(()=>b.remove(),4000)});
})();
