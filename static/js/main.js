/* TECH GARDEN — PORTFOLIO JS v5 */
document.addEventListener('DOMContentLoaded',()=>{

  /* ── PROGRESS BAR ── */
  const prog=document.getElementById('prog');
  if(prog) window.addEventListener('scroll',()=>{
    const h=document.documentElement,b=document.body;
    const st=h.scrollTop||b.scrollTop;
    const sh=h.scrollHeight-h.clientHeight;
    prog.style.width=(st/sh*100)+'%';
  },{passive:true});

  /* ── CURSOR ── */
  const cur=document.getElementById('cur');
  const ring=document.getElementById('cur-ring');
  if(cur&&ring){
    let rx=0,ry=0,cx=0,cy=0;
    document.addEventListener('mousemove',e=>{
      cx=e.clientX;cy=e.clientY;
      cur.style.left=cx+'px';cur.style.top=cy+'px';
    },{passive:true});
    (function loop(){
      rx+=(cx-rx)*.12;ry+=(cy-ry)*.12;
      ring.style.left=rx+'px';ring.style.top=ry+'px';
      requestAnimationFrame(loop);
    })();
    document.querySelectorAll('a,button,.pf,.tc-b,.tc-dot,.pcard-btn,.nav-btn,.mag').forEach(el=>{
      el.addEventListener('mouseenter',()=>document.body.classList.add('ch'));
      el.addEventListener('mouseleave',()=>document.body.classList.remove('ch'));
    });
    document.addEventListener('mousedown',()=>document.body.classList.add('cc'));
    document.addEventListener('mouseup',()=>document.body.classList.remove('cc'));
  }

  /* ── NAVBAR ── */
  const nav=document.querySelector('.nav');
  const tog=document.getElementById('navTog');
  const links=document.getElementById('navLinks');
  window.addEventListener('scroll',()=>nav?.classList.toggle('on',scrollY>30),{passive:true});
  tog?.addEventListener('click',()=>links?.classList.toggle('open'));
  links?.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>links.classList.remove('open')));

  /* ── TYPING ── */
  const tEl=document.getElementById('tText');
  if(tEl){
    const words=['Full Stack Systems','ML Pipelines','Automation Tools','High-Traffic APIs','SEO Content','SaaS Products'];
    let wi=0,ci=0,del=false;
    function tick(){
      const w=words[wi];
      tEl.textContent=del?w.slice(0,ci--):w.slice(0,ci++);
      let ms=del?50:90;
      if(!del&&ci>w.length){ms=2000;del=true;}
      else if(del&&ci<0){del=false;wi=(wi+1)%words.length;ci=0;ms=300;}
      setTimeout(tick,ms);
    }
    tick();
  }

  /* ── SCRAMBLE TEXT ── */
  const chars='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*';
  function scramble(el,final,duration=600){
    let frame=0,total=Math.round(duration/33);
    const orig=final;
    const t=setInterval(()=>{
      frame++;
      const progress=frame/total;
      el.textContent=orig.split('').map((c,i)=>{
        if(i<Math.floor(progress*orig.length)) return orig[i];
        return c===' '?' ':chars[Math.floor(Math.random()*chars.length)];
      }).join('');
      if(frame>=total){el.textContent=orig;clearInterval(t);}
    },33);
  }

  /* ── COUNT-UP ── */
  function countUp(el){
    const t=+el.dataset.count,s=Math.max(1,Math.ceil(t/60));
    let n=0;const iv=setInterval(()=>{n=Math.min(n+s,t);el.textContent=n;if(n>=t)clearInterval(iv);},25);
  }
  const cEls=document.querySelectorAll('[data-count]');
  if(cEls.length){
    const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){countUp(e.target);io.unobserve(e.target);}});},{threshold:.5});
    cEls.forEach(el=>io.observe(el));
  }

  /* ── HERO NAME LOAD ── */
  const hn2=document.querySelector('.hn2');
  if(hn2) setTimeout(()=>hn2.classList.add('loaded'),400);

  /* ── SCROLL REVEAL ── */
  const rvEls=document.querySelectorAll('.rv,.rv-l,.rv-r,.rv-s');
  if(rvEls.length){
    const ro=new IntersectionObserver(es=>{
      es.forEach((e,i)=>{if(e.isIntersecting){setTimeout(()=>e.target.classList.add('in'),i*65);ro.unobserve(e.target);}});
    },{threshold:.07,rootMargin:'0px 0px -30px 0px'});
    rvEls.forEach(el=>ro.observe(el));
  }

  /* ── SECTION HEADING SCRAMBLE ── */
  const secTitles=document.querySelectorAll('.sec-title');
  if(secTitles.length){
    const so=new IntersectionObserver(es=>{
      es.forEach(e=>{
        if(e.isIntersecting){
          const spans=e.target.querySelectorAll('.hg,.hl');
          spans.forEach(s=>scramble(s,s.textContent,700));
          so.unobserve(e.target);
        }
      });
    },{threshold:.3});
    secTitles.forEach(el=>so.observe(el));
  }

  /* ── SKILL BARS ── */
  const bars=document.querySelectorAll('.sk-bar[data-w]');
  if(bars.length){
    const bo=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.style.width=e.target.dataset.w+'%';bo.unobserve(e.target);}});},{threshold:.15});
    bars.forEach(b=>bo.observe(b));
  }

  /* ── SPOTLIGHT (mouse light on cards) ── */
  document.querySelectorAll('.sk-cell,.svc,.hcard').forEach(card=>{
    card.addEventListener('mousemove',e=>{
      const r=card.getBoundingClientRect();
      card.style.setProperty('--mx',((e.clientX-r.left)/r.width*100)+'%');
      card.style.setProperty('--my',((e.clientY-r.top)/r.height*100)+'%');
    });
  });

  /* ── MAGNETIC BUTTONS ── */
  document.querySelectorAll('.mag').forEach(wrap=>{
    const btn=wrap.querySelector('a,button')||wrap;
    wrap.addEventListener('mousemove',e=>{
      const r=wrap.getBoundingClientRect();
      const dx=e.clientX-r.left-r.width/2;
      const dy=e.clientY-r.top-r.height/2;
      btn.style.transform=`translate(${dx*.28}px,${dy*.28}px)`;
    });
    wrap.addEventListener('mouseleave',()=>{
      btn.style.transform='';
      btn.style.transition='transform .5s cubic-bezier(.34,1.56,.64,1)';
      setTimeout(()=>btn.style.transition='',500);
    });
  });

  /* ── TESTIMONIALS ── */
  const track=document.getElementById('testiTrack');
  const dotsC=document.getElementById('tDots');
  if(track&&dotsC){
    const cards=track.querySelectorAll('.tcard');
    let cur2=0;
    cards.forEach((_,i)=>{
      const d=document.createElement('button');
      d.className='tc-dot'+(i===0?' on':'');
      d.addEventListener('click',()=>go(i));
      dotsC.appendChild(d);
    });
    function go(n){
      cur2=((n%cards.length)+cards.length)%cards.length;
      track.style.transform=`translateX(-${cur2*100}%)`;
      dotsC.querySelectorAll('.tc-dot').forEach((d,i)=>d.classList.toggle('on',i===cur2));
    }
    document.getElementById('tcPrev')?.addEventListener('click',()=>go(cur2-1));
    document.getElementById('tcNext')?.addEventListener('click',()=>go(cur2+1));
    setInterval(()=>go(cur2+1),5500);
  }

  /* ── PORTFOLIO FILTER/SEARCH ── */
  const pfGrid=document.getElementById('portGrid');
  if(pfGrid){
    const pcards=Array.from(pfGrid.querySelectorAll('.pcard'));
    const filters=document.querySelectorAll('.pf');
    const search=document.getElementById('portSearch');
    let af='all',term='';
    function applyPF(){
      pcards.forEach(c=>{
        const catOk=af==='all'||c.dataset.cat===af;
        const sOk=!term||c.querySelector('h3').textContent.toLowerCase().includes(term)||c.querySelector('p').textContent.toLowerCase().includes(term);
        c.classList.toggle('hide',!(catOk&&sOk));
      });
    }
    filters.forEach(b=>b.addEventListener('click',()=>{
      filters.forEach(x=>x.classList.remove('on'));b.classList.add('on');af=b.dataset.filter;applyPF();
    }));
    search?.addEventListener('input',e=>{term=e.target.value.toLowerCase().trim();applyPF();});
  }

  /* ── CONTACT FORM ── */
  const form=document.getElementById('cForm');
  if(form){
    form.addEventListener('submit',async e=>{
      e.preventDefault();
      const btn=document.getElementById('cBtn'),fb=document.getElementById('cFb');
      const txt=document.getElementById('cTxt'),ldr=document.getElementById('cLdr');
      txt.style.display='none';ldr.style.display='inline';btn.disabled=true;
      try{
        const res=await fetch('/contact',{method:'POST',body:new FormData(form)});
        const j=await res.json();
        fb.className='ffb '+(j.success?'ok':'err');
        fb.textContent=j.success?"Message sent! I'll reply within 24 hours.":"Please check your details and try again.";
        if(j.success) form.reset();
      }catch{fb.className='ffb err';fb.textContent='Something went wrong. Please email directly.';}
      txt.style.display='inline';ldr.style.display='none';btn.disabled=false;
    });
  }

  /* ── PROJECT MODAL ── */
  const modalBg=document.getElementById('mBg');
  const modalBody=document.getElementById('mBody');
  document.querySelectorAll('.pcard-btn').forEach(btn=>{
    btn.addEventListener('click',()=>{
      const p=JSON.parse(btn.dataset.project);
      modalBody.innerHTML=`
        ${p.image_url?`<div class="modal-cover"><img src="${p.image_url}" alt="${p.title}" loading="lazy"></div>`:''}
        <div class="modal-cat">${p.category.replace(/-/g,' ')}</div>
        <h2>${p.title}</h2>
        <p>${p.long_description||p.description}</p>
        <div class="modal-techs">${(p.technologies||[]).map(t=>`<span>${t}</span>`).join('')}</div>
        <div class="modal-links">
          ${p.live_url&&p.live_url!=='#'?`<a href="${p.live_url}" target="_blank" class="btn-g" style="cursor:pointer">Live Demo ↗</a>`:''}
          ${p.github_url&&p.github_url!=='#'?`<a href="${p.github_url}" target="_blank" class="btn-o" style="cursor:pointer">GitHub ↗</a>`:''}
        </div>`;
      modalBg.classList.add('open');
      document.body.style.overflow='hidden';
    });
  });
  const closeMod=()=>{modalBg?.classList.remove('open');document.body.style.overflow='';};
  document.getElementById('mClose')?.addEventListener('click',closeMod);
  modalBg?.addEventListener('click',e=>{if(e.target===modalBg)closeMod();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMod();});

  /* ── ADMIN DELETE ── */
  document.querySelectorAll('[data-del]').forEach(btn=>{
    btn.addEventListener('click',async()=>{
      if(!confirm('Delete this item?')) return;
      const csrf=document.querySelector('meta[name=csrf-token]')?.content||'';
      const res=await fetch(btn.dataset.del,{method:'POST',headers:{'X-CSRFToken':csrf}});
      if(res.ok) btn.closest('tr')?.remove();
    });
  });

  /* ── ADMIN MARK-READ ── */
  document.querySelectorAll('[data-read]').forEach(btn=>{
    btn.addEventListener('click',async()=>{
      const csrf=document.querySelector('meta[name=csrf-token]')?.content||'';
      const res=await fetch(btn.dataset.read,{method:'POST',headers:{'X-CSRFToken':csrf}});
      if(res.ok){
        const id=btn.dataset.read.match(/\/(\d+)\//)?.[1];
        if(id){const b=document.getElementById('bdg-'+id);if(b){b.className='bdg bdg-ok';b.textContent='Read';}}
        btn.remove();
      }
    });
  });

  /* ── GSAP HERO ── */
  if(typeof gsap!=='undefined'){
    gsap.registerPlugin(ScrollTrigger);
    const tl=gsap.timeline({defaults:{ease:'power4.out'}});
    tl.from('.hero-eyebrow',{opacity:0,y:12,duration:.5,delay:.15})
      .from('.hn1',{opacity:0,y:50,duration:.8},'-=.2')
      .from('.hn2',{opacity:0,y:50,duration:.8},'-=.6')
      .from('.hero-role',{opacity:0,y:20,duration:.5},'-=.4')
      .from('.hero-bio',{opacity:0,y:16,duration:.5},'-=.3')
      .from('.hero-btns',{opacity:0,y:14,duration:.5},'-=.3')
      .from('.hero-stats',{opacity:0,y:12,duration:.5},'-=.25')
      .from('.hero-r',{opacity:0,x:40,duration:.8},'-=.8');

    /* Parallax */
    gsap.to('#hCanvas',{yPercent:30,ease:'none',scrollTrigger:{trigger:'.hero',scrub:true}});
  }
});
