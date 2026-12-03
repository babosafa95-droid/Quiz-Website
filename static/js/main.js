const soundToggle=document.getElementById('soundToggle');
if(soundToggle){soundToggle.addEventListener('click',()=>{const on=soundToggle.dataset.on!=='true';soundToggle.dataset.on=String(on);soundToggle.innerHTML=(on?'♫':'♪')+' <span>Sound '+(on?'On':'Off')+'</span>';});}
const screenToggle=document.getElementById('screenToggle');
if(screenToggle){screenToggle.addEventListener('click',()=>{if(!document.fullscreenElement){document.documentElement.requestFullscreen?.();}else{document.exitFullscreen?.();}});}
const textToggle=document.getElementById('textToggle');
if(textToggle){textToggle.addEventListener('click',()=>{document.body.classList.toggle('large-text');document.body.style.fontSize=document.body.classList.contains('large-text')?'1.08em':'';});}
