/* Project rail: progressive enhancement for .rail scroll-snap carousels. */
(function(){
  function init(r){
    var t=r.querySelector('.rail-track'), items=[].slice.call(t.children);
    if(items.length<2) return;
    var ctl=r.querySelector('.rail-ctl'), prev=r.querySelector('.rail-prev'), next=r.querySelector('.rail-next'),
        cur=r.querySelector('.rail-cur'), bar=r.querySelector('.rail-progress span');
    ctl.hidden=false; r.classList.add('is-ready');
    function motion(){return matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}
    function step(){return items[0].getBoundingClientRect().width+(parseFloat(getComputedStyle(t).columnGap)||0)}
    function update(){
      var max=t.scrollWidth-t.clientWidth, x=t.scrollLeft;
      var i=x>=max-2?items.length-1:Math.round(x/step());
      cur.textContent=Math.min(items.length,i+1);
      prev.disabled=x<=2; next.disabled=x>=max-2;
      bar.style.width=(max>0?(t.clientWidth+x)/t.scrollWidth*100:100)+'%';
    }
    var raf; t.addEventListener('scroll',function(){cancelAnimationFrame(raf);raf=requestAnimationFrame(update)},{passive:true});
    addEventListener('resize',update);
    prev.addEventListener('click',function(){t.scrollBy({left:-step(),behavior:motion()})});
    next.addEventListener('click',function(){t.scrollBy({left:step(),behavior:motion()})});
    /* Mouse drag (touch and trackpads already scroll natively) */
    var down=false,moved=false,sx=0,sl=0;
    t.addEventListener('pointerdown',function(ev){if(ev.pointerType!=='mouse'||ev.button!==0)return;down=true;moved=false;sx=ev.clientX;sl=t.scrollLeft});
    addEventListener('pointermove',function(ev){if(!down)return;var dx=ev.clientX-sx;if(!moved&&Math.abs(dx)>6){moved=true;t.classList.add('dragging')}if(moved)t.scrollLeft=sl-dx});
    addEventListener('pointerup',function(){if(!down)return;down=false;if(!moved)return;
      var i=Math.round(t.scrollLeft/step());t.classList.remove('dragging');t.scrollTo({left:i*step(),behavior:motion()});
      t.addEventListener('click',function(c){c.preventDefault();c.stopPropagation()},{capture:true,once:true})});
    update();
  }
  document.addEventListener('DOMContentLoaded',function(){[].forEach.call(document.querySelectorAll('.rail'),init)});
})();
