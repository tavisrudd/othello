// One dialog per document, shared by the main reader and its stacked panes.
;((captions)=>{
  const base=new URL(doc+'visual_proof/',document.baseURI);
  const dialog=document.createElement('dialog');
  dialog.id='plateViewer';
  dialog.setAttribute('aria-label','Visual guide');
  dialog.innerHTML=`
    <div class="plateTools">
      <div class="plateGroup">
        <button id="platePrev" aria-label="Previous plate" title="Previous plate (←)">←</button>
        <span id="plateCount" aria-live="polite" aria-atomic="true"></span>
        <button id="plateNext" aria-label="Next plate" title="Next plate (→)">→</button>
      </div>
      <div class="plateGroup plateZoom">
        <button id="plateZoomOut" aria-label="Zoom out">−</button>
        <button id="plateFit">Fit</button>
        <button id="plateZoomIn" aria-label="Zoom in">+</button>
      </div>
      <button id="plateClose" autofocus title="Close (Esc)">Close ×</button>
    </div>
    <div id="plateViewport" tabindex="0" aria-label="Plate image">
      <img draggable="false" alt="">
      <p role="status" hidden>Unable to load this plate. <a>Open the guide PDF</a></p>
    </div>`;
  document.body.append(dialog);
  const view=$('plateViewport'),image=view.querySelector('img'),error=view.querySelector('p');
  const prev=$('platePrev'),next=$('plateNext'),close=$('plateClose');
  let number,scale,opener,gesture,backdrop=false;
  function anchor(x,y){
    const rect=image.getBoundingClientRect(),frame=view.getBoundingClientRect();
    const fx=rect.width?(frame.left+x-rect.left)/rect.width:.5;
    const fy=rect.height?(frame.top+y-rect.top)/rect.height:.5;
    return {fx,fy};
  }
  function zoom(value,x=view.clientWidth/2,y=view.clientHeight/2,focus=anchor(x,y)){
    scale=Math.min(8,Math.max(1,value));
    if(image.naturalWidth){
      // At Fit, one source pixel occupies at most one physical display pixel.
      // Measure the viewport without zoom scrollbars so Fit restores its original size.
      const density=window.devicePixelRatio||1;
      const available=Math.min(view.offsetWidth,view.offsetHeight*image.naturalWidth/image.naturalHeight);
      const pixels=Math.min(image.naturalWidth,Math.floor(available*density));
      image.style.width=(pixels*scale/density)+'px';
      view.scrollLeft=focus.fx*image.offsetWidth-x;
      view.scrollTop=focus.fy*image.offsetHeight-y;
    }
    $('plateZoomOut').disabled=scale===1;
    $('plateZoomIn').disabled=scale===8;
  }
  function page(n){
    if(n<1||n>captions.length)return;
    gesture=null;
    number=n;
    $('plateCount').textContent='Plate '+n+' / '+captions.length;
    const active=document.activeElement;
    prev.disabled=n===1;
    next.disabled=n===captions.length;
    if(active===prev&&prev.disabled)next.focus();
    if(active===next&&next.disabled)prev.focus();
    error.hidden=true;
    image.hidden=false;
    image.alt=captions[n-1];
    image.src=new URL('pages/page-'+(profile?.guidePages?.[n] ?? n+1)+'.png',base);
    error.querySelector('a').hash='page='+(n+1);
    zoom(1);
  }
  image.onload=()=>zoom(scale);
  image.onerror=()=>{image.hidden=true;error.hidden=false};
  new ResizeObserver(()=>{if(dialog.open)zoom(scale)}).observe(view);
  image.onclick=e=>{
    if(e.pointerType==='touch'||e.sourceCapabilities?.firesTouchEvents||
       matchMedia('(pointer:coarse), (max-width:720px)').matches)return;
    const rect=view.getBoundingClientRect();
    zoom(scale===8?1:scale*2,e.clientX-rect.left,e.clientY-rect.top);
  };
  // Keep the original image point under the midpoint as both fingers move.
  function pair([a,b]){
    const r=view.getBoundingClientRect();
    return {x:(a.clientX+b.clientX)/2-r.left,y:(a.clientY+b.clientY)/2-r.top,
      distance:Math.max(1,Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY))};
  }
  function single(t,swipe){
    return {x:t.clientX,y:t.clientY,left:view.scrollLeft,top:view.scrollTop,swipe};
  }
  view.addEventListener('touchstart',e=>{
    if(image.hidden||!image.naturalWidth)return;
    e.preventDefault();
    if(e.touches.length===1)gesture=single(e.touches[0],scale===1);
    else if(e.touches.length===2){
      const {x,y,distance}=pair(e.touches);
      gesture={focus:anchor(x,y),distance,scale};
    }else gesture=null;
  },{passive:false});
  view.addEventListener('touchmove',e=>{
    if(!gesture)return;
    e.preventDefault();
    if(gesture.focus&&e.touches.length===2){
      const {x,y,distance}=pair(e.touches);
      zoom(gesture.scale*distance/gesture.distance,x,y,gesture.focus);
    }else if(!gesture.swipe&&e.touches.length===1){
      view.scrollLeft=gesture.left+gesture.x-e.touches[0].clientX;
      view.scrollTop=gesture.top+gesture.y-e.touches[0].clientY;
    }
  },{passive:false});
  view.addEventListener('touchend',e=>{
    if(!gesture)return;
    const start=gesture;
    // Lifting one finger after a pinch can start a pan, never a page turn.
    gesture=e.touches.length===1?single(e.touches[0],false):null;
    if(!start.swipe||e.touches.length)return;
    const dx=e.changedTouches[0].clientX-start.x,dy=e.changedTouches[0].clientY-start.y;
    if(Math.abs(dx)>=Math.min(80,view.clientWidth*.15)&&Math.abs(dx)>1.5*Math.abs(dy))
      page(number-Math.sign(dx));
  });
  view.addEventListener('touchcancel',()=>{gesture=null});
  prev.onclick=()=>page(number-1);
  next.onclick=()=>page(number+1);
  $('plateZoomIn').onclick=()=>zoom(scale*2);
  $('plateZoomOut').onclick=()=>zoom(scale/2);
  $('plateFit').onclick=()=>zoom(1);
  close.onclick=()=>dialog.close();
  dialog.onpointerdown=e=>{backdrop=e.target===dialog};
  dialog.onclick=e=>{
    if(backdrop&&e.target===dialog)dialog.close();
    backdrop=false;
  };
  dialog.onkeydown=e=>{
    if(e.altKey||e.ctrlKey||e.metaKey)return;
    switch(e.key){
      case 'Escape':dialog.close();break;
      case 'ArrowLeft':page(number-1);break;
      case 'ArrowRight':page(number+1);break;
      case 'Home':page(1);break;
      case 'End':page(captions.length);break;
      case '+':case '=':zoom(scale*2);break;
      case '-':zoom(scale/2);break;
      case '0':zoom(1);break;
      default:return;
    }
    e.stopPropagation();e.preventDefault();
  };
  dialog.onclose=()=>opener?.focus({preventScroll:true});
  document.addEventListener('click',e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||dialog.open)return;
    const link=e.composedPath().find(el=>el.tagName==='A');
    if(!link||!link.href.startsWith(base.href))return;
    const match=link.href.slice(base.href.length).match(/^(?:[^/]+\.pdf#page=(\d+)|pages\/page-(\d+)\.png)$/);
    if(!match)return;
    const n=Number(match[1]||match[2])-1;
    if(n<1||n>captions.length)return;
    e.preventDefault();e.stopPropagation();
    opener=link;
    error.querySelector('a').href=link.getRootNode().getElementById('plate')?.href||link.href;
    dialog.showModal();
    page(n);
  },true);
})(plateCaptions);
