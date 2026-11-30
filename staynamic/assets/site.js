(function(){
  'use strict';
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $=function(s,r){return (r||document).querySelector(s);};
  var $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s));};
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  var ticking=false,scrollers=[];
  function onScroll(fn){scrollers.push(fn);fn();}
  addEventListener('scroll',function(){if(ticking)return;ticking=true;requestAnimationFrame(function(){scrollers.forEach(function(f){f();});ticking=false;});},{passive:true});
  addEventListener('resize',function(){scrollers.forEach(function(f){f();});});
  function progress(el){var r=el.getBoundingClientRect(),h=el.offsetHeight-innerHeight;return Math.min(1,Math.max(0,-r.top/(h||1)));}

  /* nav: solid after scrolling */
  var nav=$('.nav');
  if(nav)onScroll(function(){nav.classList.toggle('solid',scrollY>40);});

  /* full-screen menu */
  var menu=$('#menu'),burger=$('#burger');
  if(menu&&burger){
    var close=$('#menuClose');
    function setMenu(o){menu.classList.toggle('open',o);menu.setAttribute('aria-hidden',String(!o));burger.setAttribute('aria-expanded',String(o));document.body.style.overflow=o?'hidden':'';if(o)close.focus();else burger.focus();}
    burger.addEventListener('click',function(){setMenu(true);});
    close.addEventListener('click',function(){setMenu(false);});
    addEventListener('keydown',function(e){if(e.key==='Escape'&&menu.classList.contains('open'))setMenu(false);});
    $$('a',menu).forEach(function(a){a.addEventListener('click',function(){setMenu(false);});});
  }

  /* home: floating photos drift with scroll and pointer */
  var fls=$$('.fl');
  if(fls.length&&!reduce){
    var mx=0,my=0;
    addEventListener('pointermove',function(e){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5;apply();},{passive:true});
    function apply(){var y=scrollY;fls.forEach(function(f){var d=+f.dataset.d||1;f.style.transform='translate3d('+(mx*24*d)+'px,'+(my*18*d-y*.25*d)+'px,0)';});}
    onScroll(apply);
  }

  /* expand: small image grows to full-bleed */
  $$('.expand').forEach(function(ex){if(reduce)return;onScroll(function(){var p=progress(ex);ex.style.setProperty('--e',Math.min(1,p*1.6).toFixed(3));});});

  /* stacked cards: previous card recedes */
  var cards=$$('.scard');
  if(cards.length&&!reduce)onScroll(function(){cards.forEach(function(c,i){var next=cards[i+1];if(!next){c.style.transform='';return;}
    var r=next.getBoundingClientRect(),t=Math.min(1,Math.max(0,1-r.top/innerHeight));c.style.transform='scale('+(1-t*.08)+')';c.style.filter='brightness('+(1-t*.5)+')';});});

  /* word list: image follows the cursor */
  var cur=$('#cursorImg');
  if(cur){var ci=$('img',cur);
    $$('.wlist a[data-img]').forEach(function(a){
      a.addEventListener('mouseenter',function(){ci.src=a.dataset.img;cur.classList.add('on');});
      a.addEventListener('mouseleave',function(){cur.classList.remove('on');});
    });
    addEventListener('pointermove',function(e){cur.style.left=e.clientX+'px';cur.style.top=e.clientY+'px';},{passive:true});
  }

  /* reveal: visible at rest, travels in when scrolled to */
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.remove('pre');io.unobserve(en.target);}});},{rootMargin:'0px 0px -8% 0px'});
    $$('.rv').forEach(function(el){if(el.getBoundingClientRect().top>innerHeight){el.classList.add('pre');io.observe(el);}});
  }

  /* journey (Für Vermieter): pinned phone, scroll-driven steps */
  var jr=$('#journey');
  if(jr){
    var jts=$$('.jt',jr),scrs=$$('.scr',jr),bgs=$$('.journey-bg img',jr),jb=$$('.jnav button',jr),N=jts.length,idx=-1,ph=$('.jphone .phone',jr);
    function setJ(i){if(i===idx)return;idx=i;[jts,scrs,bgs].forEach(function(l){l.forEach(function(el,j){el.classList.toggle('on',j===i);});});
      jb.forEach(function(b,j){b.setAttribute('aria-current',String(j===i));});ph.style.setProperty('--tilt',(i%2?'9deg':'-9deg'));}
    onScroll(function(){setJ(Math.min(N-1,Math.floor(progress(jr)*N*.999)));});
    jb.forEach(function(b,j){b.addEventListener('click',function(){var h=jr.offsetHeight-innerHeight;scrollTo({top:jr.offsetTop+h*(j+.5)/N,behavior:reduce?'auto':'smooth'});});});
  }

  /* houses filter */
  var fb=$$('.filters button');
  if(fb.length){
    function filt(v){fb.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.f===v));});
      var shown=0;$$('.hcard[data-r]').forEach(function(c){c.hidden=!(v==='alle'||c.dataset.r===v);if(!c.hidden)shown++;});var en=$('#emptyNote');if(en)en.hidden=shown>0;}
    fb.forEach(function(b){b.addEventListener('click',function(){filt(b.dataset.f);try{history.replaceState(null,'','#'+b.dataset.f);}catch(e){}});});
    var h=(location.hash||'').slice(1);if(h&&fb.some(function(b){return b.dataset.f===h;}))filt(h);
  }

  /* house-naming tool */
  var nf=$('#nf');
  if(nf){
    var looks={kueste:{img:'assets/img/usedom-haus.webp',c:'#106e8a',a:'#ff6b45',phrase:'an der Küste',icon:'M64 0 q12-10 24 0 t24 0 t24 0',fill:false,off:16},
      wasser:{img:'assets/img/achterwasser.webp',c:'#1c4060',a:'#43c3c9',phrase:'am Wasser',icon:'M64 -4 q12-8 24 0 t24 0 t24 0 M70 6 q10-7 20 0 t20 0 t20 0',fill:false,off:18},
      wald:{img:'assets/img/usedom-kiefern.webp',c:'#2f5a46',a:'#d8a24a',phrase:'im Wald',icon:'M86 8 l14-26 l14 26 z M70 8 l11-20 l11 20 z M108 8 l11-20 l11 20 z',fill:true,off:30},
      berge:{img:'assets/img/kuhhaut-balkon.webp',c:'#5a3b2a',a:'#d8a24a',phrase:'in den Bergen',icon:'M62 8 l24-30 l13 16 l11-12 l28 26 z',fill:true,off:34}};
    var moods={boheme:{claim:'Boheme Getaway',fam:'Instrument Serif,Georgia,serif',style:'italic',weight:400,max:30,ring:'SEIT 2026'},
      klassisch:{claim:'Sommerfrische',fam:'Instrument Serif,Georgia,serif',style:'normal',weight:400,max:28,ring:'EST. 2026'},
      modern:{claim:'Retreat',fam:'Poppins,sans-serif',style:'normal',weight:700,max:20,ring:'2026'}};
    function split(n){var w=n.split(/\s+/);if(n.length<=11||w.length<2)return [n];var best=1,d=1e9;for(var k=1;k<w.length;k++){var x=Math.abs(w.slice(0,k).join(' ').length-w.slice(k).join(' ').length);if(x<d){d=x;best=k;}}return [w.slice(0,best).join(' '),w.slice(best).join(' ')];}
    function render(){
      var name=$('#n-name').value.trim()||'Ihr Haus',place=$('#n-place').value.trim()||'Ihr Ort';
      var L=looks[$('input[name=land]:checked').value],M=moods[$('input[name=mood]:checked').value],claim=M.claim+' '+L.phrase;
      var img=$('#pv-img');if(img.getAttribute('src')!==L.img)img.setAttribute('src',L.img);
      $('#pv-name').textContent=name;$('#pv-place').textContent=place;$('#pv-claim').textContent=claim;
      var shown=M.weight===700?name.toUpperCase():name,lines=split(shown),longest=Math.max.apply(null,lines.map(function(l){return l.length;}));
      var fs=Math.max(11,Math.min(M.max,Math.floor(118/(longest*(M.weight===700?.62:.46))))),y0=lines.length===1?94:84;
      var top=(place+' · '+claim).toUpperCase();if(top.length>36)top=place.toUpperCase();
      var iconY=Math.min(150,y0+(lines.length-1)*(fs+3)+L.off);
      $('#pv-badge').innerHTML='<defs><path id="arcT" d="M28 100 a72 72 0 0 1 144 0"/><path id="arcB" d="M24 100 a76 76 0 0 0 152 0"/></defs>'+
        '<circle cx="100" cy="100" r="96" fill="#fbf8f2"/><circle cx="100" cy="100" r="89" fill="none" stroke="'+L.c+'" stroke-width="3"/><circle cx="100" cy="100" r="64" fill="none" stroke="'+L.c+'" stroke-width=".8" opacity=".45"/>'+
        '<text font-family="Poppins,sans-serif" font-weight="600" font-size="9" letter-spacing="2.2" fill="'+L.c+'"><textPath href="#arcT" startOffset="50%" text-anchor="middle">'+esc(top)+'</textPath></text>'+
        '<text font-family="Poppins,sans-serif" font-weight="600" font-size="8.5" letter-spacing="3" fill="'+L.a+'" dy="-3"><textPath href="#arcB" startOffset="50%" text-anchor="middle">'+esc(M.ring)+'</textPath></text>'+
        lines.map(function(l,i){return '<text x="100" y="'+(y0+i*(fs+3))+'" text-anchor="middle" font-family="'+M.fam+'" font-style="'+M.style+'" font-weight="'+M.weight+'" font-size="'+fs+'" fill="'+L.c+'">'+esc(l)+'</text>';}).join('')+
        '<path d="'+L.icon+'" transform="translate(0,'+iconY+')" fill="'+(L.fill?L.a:'none')+'" stroke="'+L.a+'" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>';
      $('#pv-badge').setAttribute('aria-label','Logo-Skizze für '+name);
      var go=$('#n-go');if(go)go.href='kontakt.html?haus='+encodeURIComponent(name+(place?', '+place:''));
    }
    nf.addEventListener('input',render);nf.addEventListener('change',render);nf.addEventListener('submit',function(e){e.preventDefault();});
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(render);render();
  }

  /* contact form: prefill, validate, send to HubSpot (same portal as grenford.de) */
  var HS_URL='https://api.hsforms.com/submissions/v3/integration/submit/146610940/cd06de30-eaee-4d74-b9e2-52d8f2dccae4';
  var cf=$('#cf');
  if(cf){
    try{var qs=new URLSearchParams(location.search);if(qs.get('haus'))$('#f-house').value=qs.get('haus');
      if(qs.get('paket')){var s=$('#f-pkg');[].forEach.call(s.options,function(o){if(o.value===qs.get('paket'))s.value=o.value;});}}catch(e){}
    function send(fields){return fetch(HS_URL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:fields,context:{pageUri:location.href,pageName:document.title}})}).then(function(r){return r.ok;}).catch(function(){return false;});}
    cf.addEventListener('submit',function(e){e.preventDefault();var err=$('#formErr');err.hidden=true;
      if(cf.elements._hp.value){$('#formDone').hidden=false;cf.hidden=true;return;}
      cf.classList.add('tried');if(!cf.reportValidity())return;
      var full=cf.elements.name.value.trim(),parts=full.split(/\s+/),first=parts.shift()||'',last=parts.join(' ');
      var msg='[STAYNAMIC] Anliegen: '+cf.elements.pkg.value+(cf.elements.house.value.trim()?'\nHaus: '+cf.elements.house.value.trim():'')+'\n\n'+cf.elements.message.value.trim();
      var brand=/(^|\.)staynamic\.com$/.test(location.hostname)?'staynamic':'staynamic_test';
      var base=[{name:'firstname',value:first},{name:'lastname',value:last},{name:'email',value:cf.elements.email.value.trim()},{name:'phone',value:cf.elements.phone.value.trim()},{name:'subject',value:'general'},{name:'message',value:msg}];
      var btn=$('#f-send'),label=btn.innerHTML;btn.disabled=true;btn.textContent='Wird gesendet …';
      /* try with brand "staynamic"; if the HubSpot form does not know that value, resend without it */
      send(base.concat([{name:'brand',value:brand}])).then(function(ok){return ok||send(base);}).then(function(ok){
        btn.disabled=false;btn.innerHTML=label;
        if(ok){cf.hidden=true;var d=$('#formDone');d.hidden=false;d.focus();}else{err.hidden=false;}
      });
    });
  }

  /* map: two-click consent, remembered per browser */
  var MAPKEY='staynamic-maps-ok';
  function loadMap(el){if(!el||el.querySelector('iframe'))return;var f=document.createElement('iframe');f.src=el.dataset.mapSrc;f.title=el.dataset.mapTitle||'Karte';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.allowFullscreen=true;
    var ph=$('.map-ph',el);el.appendChild(f);if(ph)ph.remove();}
  $$('.map[data-map-src]').forEach(function(el){
    var b=$('[data-map-load]',el),rem=$('#map-remember',el)||$('input[type=checkbox]',el);
    if(b)b.addEventListener('click',function(){if(rem&&rem.checked){try{localStorage.setItem(MAPKEY,'1');}catch(e){}}loadMap(el);});
    try{if(localStorage.getItem(MAPKEY)==='1')loadMap(el);}catch(e){}
  });

  /* newsletter (draft: not connected) */
  $$('.nl').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var i=$('input',f),m=f.parentNode.querySelector('.nl-msg');
    if(!/^\S+@\S+\.\S+$/.test(i.value)){m.textContent='Bitte eine gültige E-Mail-Adresse eingeben.';i.focus();return;}
    m.textContent='Vorgemerkt. Hinweis: Im Entwurf ist der Newsletter noch nicht angebunden.';});});

  /* house page: availability demo */
  var bk=$('#bookForm');
  if(bk)bk.addEventListener('submit',function(e){e.preventDefault();$('#bookMsg').textContent='Im Entwurf nicht verbunden. Auf der echten Hausseite führt dieser Button direkt in die Buchungsmaske des Gastgebers.';});

  /* decorative QR in arrival screen */
  var qr=$('#qr');
  if(qr){var q='',seed=7;for(var k=0;k<441;k++){var x=k%21,y=Math.floor(k/21),fd=(x<7&&y<7)||(x>13&&y<7)||(x<7&&y>13),on;
    if(fd){var fx=x>13?x-14:x,fy=y>13?y-14:y;on=(fx===0||fx===6||fy===0||fy===6)||(fx>=2&&fx<=4&&fy>=2&&fy<=4);}else{seed=(seed*1103515245+12345)&0x7fffffff;on=(seed>>16)%2===0;}
    q+='<i'+(on?'':' class="o"')+'></i>';}qr.innerHTML=q;}
})();
