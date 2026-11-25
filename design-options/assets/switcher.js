/* Palette (and heading-font) switcher for the design review pages. Not for production. */
(function(){
  var P=[["classic","Blue & yellow (current)","#3B5BA9","#FFD95A"],["navy","Navy & ivory","#1F3A68","#E9B949"],["forest","Forest & gold","#2F6B4F","#E7B53C"],["coral","Ink & coral","#B23E2B","#FF8A6B"],["teal","Slate & teal","#0F6E73","#7FD1C7"]];
  var F=[["jakarta","Plus Jakarta Sans (chosen 11/25)","'Plus Jakarta Sans',system-ui,sans-serif",700],["dmserif","DM Serif Display","'DM Serif Display',Georgia,serif",400],["newsreader","Newsreader","'Newsreader',Georgia,serif",600],["intertight","Inter Tight","'Inter Tight',system-ui,sans-serif",700],["manrope","Manrope","'Manrope',system-ui,sans-serif",700],["grotesk","Space Grotesk","'Space Grotesk',system-ui,sans-serif",600]];
  var root=document.documentElement, q=new URLSearchParams(location.search);
  function stored(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function keep(){var p=root.getAttribute('data-palette'),f=root.getAttribute('data-font');
    document.querySelectorAll('a[data-keep]').forEach(function(a){var u=new URL(a.href,location.href);u.searchParams.set('palette',p);if(f)u.searchParams.set('font',f);a.href=u.pathname+u.search+u.hash})}
  function set(k){root.setAttribute('data-palette',k);try{localStorage.setItem('tg-palette',k)}catch(e){}
    document.querySelectorAll('.pal .sw button[data-k]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k)});keep()}
  function setFont(k){root.setAttribute('data-font',k);try{localStorage.setItem('tg-font',k)}catch(e){}
    document.querySelectorAll('.pal .fsw button[data-f]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===k)});
    var n=document.querySelector('.pal .fname');if(n)n.textContent=(F.filter(function(x){return x[0]===k})[0]||F[0])[1];keep()}
  var cur=q.get('palette')||stored('tg-palette')||'classic';root.setAttribute('data-palette',cur);
  var fonts=root.hasAttribute('data-fonts'), curF=q.get('font')||stored('tg-font')||F[0][0];
  if(fonts)root.setAttribute('data-font',curF);
  document.addEventListener('DOMContentLoaded',function(){
    if(window.self!==window.top && !/[?&]panel=1/.test(location.search)){set(cur);if(fonts)setFont(curF);return}
    var d=document.createElement('div');d.className='pal';d.setAttribute('role','region');d.setAttribute('aria-label','Design review controls');
    var home=root.getAttribute('data-home')||'../index.html';
    d.innerHTML='<p><span>Color palette</span><a href="'+home+'" data-keep>All options</a></p><div class="sw" role="group" aria-label="Color palette"></div>'+
      (fonts?'<p class="fh"><span>Heading font</span><span class="fname"></span></p><div class="fsw" role="group" aria-label="Heading font"></div>':'')+
      '<p style="margin:8px 0 0"><button type="button" class="hide">Hide controls</button></p>';
    var g=d.querySelector('.sw');
    P.forEach(function(p){var b=document.createElement('button');b.type='button';b.dataset.k=p[0];b.title=p[1];b.setAttribute('aria-label',p[1]);b.style.setProperty('--a',p[2]);b.style.setProperty('--b',p[3]);b.addEventListener('click',function(){set(p[0])});g.appendChild(b)});
    if(fonts){var fg=d.querySelector('.fsw');F.forEach(function(f){var b=document.createElement('button');b.type='button';b.dataset.f=f[0];b.textContent='Aa';b.title=f[1];b.setAttribute('aria-label',f[1]);b.style.fontFamily=f[2];b.style.fontWeight=f[3];b.addEventListener('click',function(){setFont(f[0])});fg.appendChild(b)})}
    d.querySelector('.hide').addEventListener('click',function(){d.remove()});
    var slot=document.getElementById('pal-slot');(slot||document.body).appendChild(d);if(slot)d.querySelector('.hide').parentNode.remove();set(cur);if(fonts)setFont(curF);
  });
})();
