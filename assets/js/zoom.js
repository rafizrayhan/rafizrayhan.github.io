(function(){
  var figs=document.querySelectorAll('.body figure');
  if(!figs.length) return;
  var dlg=document.createElement('dialog');
  dlg.className='zoom-view';
  dlg.setAttribute('aria-label','Enlarged chart');
  dlg.innerHTML='<button type="button" class="zoom-close" aria-label="Close">\u00d7</button><div class="zoom-stage"><img alt=""></div><p class="zoom-cap"></p><p class="zoom-tip"></p>';
  document.body.appendChild(dlg);
  var big=dlg.querySelector('img'), cap=dlg.querySelector('.zoom-cap'), tip=dlg.querySelector('.zoom-tip'), stage=dlg.querySelector('.zoom-stage'), last=null;
  var touch=window.matchMedia('(hover:none)').matches;
  function setTip(){ tip.textContent = dlg.classList.contains('full') ? (touch?'Drag to look around. Tap the chart to fit it to the screen.':'Scroll to look around. Click the chart to fit it to the screen.') : (touch?'Tap the chart to see it at full size.':'Click the chart to see it at full size.'); }
  function open(img,text){
    big.src=img.currentSrc||img.src; big.alt=img.alt; cap.textContent=text||''; dlg.classList.remove('full'); setTip();
    last=document.activeElement;
    if(dlg.showModal) dlg.showModal(); else dlg.setAttribute('open','');
    document.documentElement.classList.add('zoom-lock');
  }
  function close(){
    if(dlg.close) dlg.close(); else dlg.removeAttribute('open');
  }
  dlg.addEventListener('close',function(){document.documentElement.classList.remove('zoom-lock'); if(last) last.focus();});
  dlg.addEventListener('click',function(e){
    if(e.target===big){ dlg.classList.toggle('full'); setTip(); if(dlg.classList.contains('full')){ stage.scrollLeft=(stage.scrollWidth-stage.clientWidth)/2; stage.scrollTop=0; } return; }
    if(e.target===stage && dlg.classList.contains('full')) return;
    close();
  });
  figs.forEach(function(f){
    var img=f.querySelector('img'); if(!img) return;
    var c=f.querySelector('figcaption');
    var b=document.createElement('button');
    b.type='button'; b.className='zoom-btn';
    b.setAttribute('aria-label','Enlarge chart'+(img.alt?': '+img.alt:''));
    img.parentNode.insertBefore(b,img); b.appendChild(img);
    var hint=document.createElement('span'); hint.className='zoom-hint'; hint.setAttribute('aria-hidden','true'); hint.textContent='Enlarge';
    b.appendChild(hint);
    b.addEventListener('click',function(){open(img,c?c.textContent:'');});
  });
})();
