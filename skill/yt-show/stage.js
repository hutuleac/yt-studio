(function(){
  var root=document.documentElement, scenes=[].slice.call(document.querySelectorAll('.scene'));
  var i=0, k=0, playing=null, calm=matchMedia('(prefers-reduced-motion:reduce)');
  root.classList.add('js');
  function all(s,q){ return [].slice.call(s.querySelectorAll(q)) }
  function last(s){ return +s.dataset.beats }
  // Value of a {beat: value} map at beat n: the latest one that has started.
  function pick(map,n){ var v; Object.keys(map).map(Number).sort(function(a,b){return a-b}).forEach(function(b){ if(b<=n||v===undefined) v=map[b] }); return v }

  function show(el,v){
    el._v=v;
    el.textContent=el.dataset.pre+v.toLocaleString(root.lang,{minimumFractionDigits:+el.dataset.dec,maximumFractionDigits:+el.dataset.dec})+el.dataset.suf;
  }
  function count(el,to,instant){
    cancelAnimationFrame(el._r); clearTimeout(el._t);
    if(instant||calm.matches) return show(el,to);
    var from=el._v||0; if(from===to) return;
    el._t=setTimeout(function(){
      var t0=performance.now(), dur=el.dataset.dur*1000;
      (function step(now){
        var p=Math.min(1,Math.max(0,(now-t0)/dur)), e=p<.5?4*p*p*p:1-Math.pow(2-2*p,3)/2;
        show(el,p===1?to:from+(to-from)*e);
        if(p<1) el._r=requestAnimationFrame(step);
      })(t0);
    },el.dataset.delay*1000);
  }
  // The whole look of a scene is a function of its beat, so any beat can be jumped to.
  function set(s,n,instant){
    if(instant) s.classList.add('instant');
    all(s,'.fx').forEach(function(el){
      var out=el.dataset.out!==undefined&&n>=+el.dataset.out;
      el.classList.toggle('on',n>=+el.dataset.b); el.classList.toggle('out',out);
    });
    all(s,'.mv').forEach(function(el){ el.style.transform=pick(JSON.parse(el.dataset.mv),n) });
    all(s,'[data-count]').forEach(function(el){ count(el,n<0?0:pick(JSON.parse(el.dataset.count),n),instant) });
    if(instant){ s.getBoundingClientRect(); s.classList.remove('instant') }
  }
  function go(n,atEnd){
    n=Math.max(0,Math.min(scenes.length-1,n));
    scenes.forEach(function(s,j){ s.classList.toggle('live',j===n) });
    i=n; k=atEnd?last(scenes[n]):0;
    if(atEnd) set(scenes[n],k,true); else { set(scenes[n],-1,true); set(scenes[n],0) }
    status();
  }
  function next(){ if(k<last(scenes[i])){ set(scenes[i],++k); status() } else if(i<scenes.length-1) go(i+1); else play(false) }
  function prev(){ if(k>0){ set(scenes[i],--k,true); status() } else if(i>0) go(i-1,true) }
  function status(){
    out.textContent=(i+1)+' / '+scenes.length;
    var beats=last(scenes[i])+1;
    // One dot per press the scene still has in it, filled as they are used: all full means the next press leaves.
    if(dots.children.length!==beats-1) dots.innerHTML=new Array(beats).join('<i></i>');
    [].forEach.call(dots.children,function(d,j){ d.classList.toggle('on',j<k) });
    bar.style.transform='scaleX('+((i+(k+1)/beats)/scenes.length)+')';
    if(live.textContent!==scenes[i].dataset.title) live.textContent=scenes[i].dataset.title;
    try{ history.replaceState(null,'','#'+(i+1)) }catch(e){}
  }

  // Autoplay: a beat every few seconds, a longer look at the finished scene. With notes open, time to read them.
  function play(on){
    clearTimeout(playing); playing=null;
    if(on) (function tick(){
      var s=scenes[i], words=s.querySelector('.say').textContent.split(/\s+/).length;
      var read=root.classList.contains('notes')?(words*330+1500)/(last(s)+1):0;
      playing=setTimeout(function(){ next(); if(playing) tick() }, Math.max(k<last(s)?3200:5000,read));
    })();
    press('play',!!playing);
  }
  function inOverview(){ return root.classList.contains('overview') }
  function overview(on){
    play(false); root.classList.toggle('overview',on);
    scenes.forEach(function(s,j){
      s.classList.toggle('here',on&&j===i);
      if(on){ set(s,last(s),true); s.tabIndex=0; s.setAttribute('role','button'); s.setAttribute('aria-label','Scene '+(j+1)+': '+s.dataset.title) }
      else { s.removeAttribute('tabindex'); s.removeAttribute('role'); s.removeAttribute('aria-label') }
    });
    press('overview',on);
    if(on) scenes[i].focus(); else go(i,true);
  }
  function notes(){ root.classList.toggle('notes'); press('notes',root.classList.contains('notes')) }
  function theme(t){ root.dataset.theme=t; try{ localStorage.setItem('deck-theme',t) }catch(e){} }
  function flip(){ theme(root.dataset.theme==='dark'?'light':'dark') }
  function full(){ if(document.fullscreenElement) document.exitFullscreen(); else if(root.requestFullscreen) root.requestFullscreen() }
  function press(act,on){ var b=hud.querySelector('[data-act='+act+']'); if(b) b.setAttribute('aria-pressed',on) }

  var hud=document.createElement('nav'), bar=document.createElement('div'), live=document.createElement('div'), dots=document.createElement('div'), out;
  hud.className='hud'; hud.setAttribute('aria-label','Presentation'); bar.className='bar'; live.className='sr'; live.setAttribute('aria-live','polite');
  dots.className='dots'; dots.setAttribute('aria-hidden','true');
  function button(act,label,d){ return '<button type="button" data-act="'+act+'" aria-label="'+label+'" title="'+label+'"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+d+'"/></svg></button>' }
  hud.innerHTML='<a href="index.html" aria-label="All presentations" title="All presentations"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 11l8-7 8 7v9H4z"/></svg></a>'
    +button('prev','Back (left arrow)','M15 5l-7 7 7 7')+'<output></output>'+button('next','Next (right arrow)','M9 5l7 7-7 7')
    +button('play','Play by itself (P)','M7 5l12 7-12 7z')+button('overview','All scenes (O)','M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z')
    +button('notes','Notes (N)','M4 6h16M4 12h16M4 18h9')+button('theme','Light or dark (D)','M20 14A8 8 0 1 1 10 4a7 7 0 0 0 10 10z')
    +button('full','Full screen (F)','M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5');
  out=hud.querySelector('output');
  document.body.append(bar,dots,hud,live);
  var acts={prev:function(){play(false);prev()},next:function(){play(false);next()},play:function(){play(!playing)},overview:function(){overview(!inOverview())},notes:notes,theme:flip,full:full};
  hud.addEventListener('click',function(e){ var b=e.target.closest('[data-act]'); if(b) acts[b.dataset.act]() });

  addEventListener('keydown',function(e){
    if(e.metaKey||e.ctrlKey||e.altKey) return;
    var key=e.key.toLowerCase(), onScene=e.target.classList&&e.target.classList.contains('scene');
    if(inOverview()){
      if((key==='enter'||key===' ')&&onScene){ e.preventDefault(); i=scenes.indexOf(e.target); overview(false) }
      else if(key==='o'||key==='escape') overview(false);
      else if(key==='d') flip();
      else if((key==='arrowright'||key==='arrowleft')&&onScene){ var t=scenes[scenes.indexOf(e.target)+(key==='arrowright'?1:-1)]; if(t) t.focus() }
      return;
    }
    if((key===' '||key==='enter')&&e.target.closest&&e.target.closest('.hud')) return;
    var f={arrowright:acts.next,pagedown:acts.next,' ':acts.next,enter:acts.next,arrowleft:acts.prev,pageup:acts.prev,
      home:function(){go(0)},end:function(){go(scenes.length-1)},o:acts.overview,p:acts.play,n:notes,d:flip,f:full}[key];
    if(f){ e.preventDefault(); f() }
  });
  var x0=null, y0=0;
  document.querySelector('main').addEventListener('click',function(e){
    var s=e.target.closest('.scene'); if(!s) return;
    if(inOverview()){ i=scenes.indexOf(s); return overview(false) }
    if(e.target.closest('.say')||swiped) return;
    (e.clientX<innerWidth*.3?acts.prev:acts.next)();
  });
  var swiped=false;
  addEventListener('touchstart',function(e){ x0=e.touches[0].clientX; y0=e.touches[0].clientY; swiped=false },{passive:true});
  addEventListener('touchend',function(e){
    if(x0===null||inOverview()) return;
    var dx=e.changedTouches[0].clientX-x0, dy=e.changedTouches[0].clientY-y0;
    if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.5){ swiped=true; (dx<0?acts.next:acts.prev)() }
  },{passive:true});
  var sleep;
  function wake(){ root.classList.add('awake'); clearTimeout(sleep); sleep=setTimeout(function(){ root.classList.remove('awake') },2200) }
  addEventListener('pointermove',wake); addEventListener('pointerdown',wake);
  addEventListener('beforeprint',function(){ scenes.forEach(function(s){ set(s,last(s),true) }) });
  addEventListener('hashchange',function(){ var n=parseInt(location.hash.slice(1),10); if(n&&n-1!==i&&!inOverview()) go(n-1) });

  window.sceneDeck={go:go,set:function(n,b){ go(n); set(scenes[n],b,true); k=b; status() },scenes:scenes,last:last};
  go((parseInt(location.hash.slice(1),10)||1)-1);
})();
