(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const narrow = matchMedia('(max-width: 960px)');
  const save = (key,value) => { try { localStorage.setItem('creeds-v1-'+key,JSON.stringify(value)); } catch {} };
  const read = (key,defaultValue) => { try { return JSON.parse(localStorage.getItem('creeds-v1-'+key)) ?? defaultValue; } catch { return defaultValue; } };
  const layoutMenu = document.querySelector('#r8-directory');
  const toggle = document.querySelector('[data-r8-toc]');
  if (layoutMenu && toggle) {
    const overlay = document.body.classList.contains('r10');
    const setMenu = (open, focus = false) => {
      layoutMenu.hidden = !open;
      toggle.setAttribute('aria-expanded',String(open));
      if (focus) (open ? layoutMenu.querySelector('[data-r8-close]') : toggle).focus({preventScroll:true});
    };
    setMenu(!overlay && !narrow.matches);
    narrow.addEventListener('change',event=>{if(!overlay)setMenu(!event.matches)});
    toggle.addEventListener('click',()=>setMenu(layoutMenu.hidden,true));
    layoutMenu.querySelector('[data-r8-close]').addEventListener('click',()=>setMenu(false,true));
    layoutMenu.addEventListener('click',event=>{
      if ((overlay||narrow.matches) && event.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown',event=>{
      if (event.key==='Escape' && !layoutMenu.hidden && (overlay||narrow.matches)) setMenu(false,true);
    });
    document.addEventListener('pointerdown',event=>{
      if ((overlay||narrow.matches) && !layoutMenu.hidden && !layoutMenu.contains(event.target) && !toggle.contains(event.target)) setMenu(false);
    });
    const search=layoutMenu.querySelector('[data-r8-search]');
    const results=layoutMenu.querySelector('[data-r8-results]');
    const directory=layoutMenu.querySelector('nav');
    let index;
    search.addEventListener('input',async()=>{
      const input=search.value.trim().toLowerCase();
      directory.hidden=Boolean(input);
      results.hidden=!input;
      if (!input) return;
      if (!index) {
        results.textContent='正在查找…';
        index=fetch('search-v8.json').then(response=>{
          if (!response.ok) throw new Error('Missing search index');
          return response.json();
        });
      }
      try {
        const entries=await index;
        if (search.value.trim().toLowerCase()!==input) return;
        const words=input.split(/\s+/);
        const hits=entries.filter(entry=>words.every(word=>(entry.title+' '+entry.category).toLowerCase().includes(word))).slice(0,14);
        results.replaceChildren();
        for(const hit of hits) {
          const a=document.createElement('a');
          a.href=hit.url;
          a.textContent=hit.title;
          const kind=document.createElement('small');
          kind.textContent=hit.category;
          a.append(kind);
          results.append(a);
        }
        if (!hits.length) results.textContent='没有匹配的标题。';
      } catch {
        index=undefined;
        results.textContent='目录搜索暂未载入。';
      }
    });
  }
  const header = document.querySelector('.r8-header');
  if (header && 'ResizeObserver' in window) {
    let previousHeight;
    new ResizeObserver(([entry])=>{
      const height = Math.ceil(entry.borderBoxSize?.[0]?.blockSize ?? header.offsetHeight);
      if (height===previousHeight) return;
      previousHeight=height;
      root.style.setProperty('--r8-header-space',height+'px');
    }).observe(header);
  }

  function unhideAnchor() {
    let id;
    try { id=decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target=document.getElementById(id);
    if (!target) return;
    let closed = target.closest('details:not([open])');
    if (!closed) return;
    while (closed) {
      closed.open=true;
      closed=closed.parentElement.closest('details:not([open])');
    }
    requestAnimationFrame(()=>target.scrollIntoView({block:'start',behavior:'instant'}));
  }
  unhideAnchor();
  addEventListener('hashchange',unhideAnchor);
  const passages=[...document.querySelectorAll('details.r8-clause')];
  const all=document.querySelector('[data-r8-all]');
  if (all) all.addEventListener('click',()=>{
    const open=passages.some(item=>!item.open);
    passages.forEach(item=>{item.open=open});
    all.textContent=open?'收起本篇全部条目':'展开本篇全部条目';
  });

  const font=document.querySelector('[data-r8-font]');
  if (font) {
    const value=Math.max(18,Math.min(28,Number(read('readingSize',22))||22));
    font.value=value;
    root.style.setProperty('--reading-size',value+'px');
    font.addEventListener('input',()=>{
      root.style.setProperty('--reading-size',font.value+'px');
      save('readingSize',Number(font.value));
    });
  }
  const motion=document.querySelector('[data-r8-motion]');
  function setMotion(enabled) {
    document.body.classList.toggle('motion-off',!enabled);
    if (motion) motion.checked=enabled;
  }
  setMotion(read('motion',!reduce.matches));
  motion?.addEventListener('change',()=>{save('motion',motion.checked);setMotion(motion.checked)});

  const settings=document.getElementById('r8-settings');
  document.querySelector('[data-r8-settings]')?.addEventListener('click',()=>settings.showModal());
  document.querySelector('[data-r8-settings-close]')?.addEventListener('click',()=>settings.close());
  const palettes=[...document.querySelectorAll('[data-r8-home-palette]')];
  function updatePalettes() {
    for (const button of palettes) button.setAttribute('aria-pressed',String(button.dataset.r8HomePalette===root.dataset.palette));
  }
  for (const button of palettes) button.addEventListener('click',()=>{
    root.dataset.palette=button.dataset.r8HomePalette;
    try {localStorage.setItem('gtstudy-v3-palette',root.dataset.palette)} catch {}
    updatePalettes();
  });
  updatePalettes();
  const appearance=document.querySelector('[data-r8-appearance]');
  appearance?.setAttribute('aria-pressed',String(root.dataset.scheme==='dark'));
  appearance?.addEventListener('click',()=>{
    const dark=root.dataset.scheme!=='dark';
    root.dataset.scheme=dark?'dark':'light';
    appearance.setAttribute('aria-pressed',String(dark));
    save('night',dark);
  });
  if (document.body.classList.contains('r8-home')) {
    const dock=document.querySelector('.corner-nav');
    const trigger=dock.querySelector('.corner-nav-toggle');
    const panel=dock.querySelector('.corner-nav-panel');
    const show=open=>{panel.hidden=!open;trigger.setAttribute('aria-expanded',String(open))};
    trigger.addEventListener('click',()=>show(panel.hidden));
    dock.addEventListener('click',event=>{
      const action=event.target.closest('[data-nav]')?.dataset.nav;
      if (!action) return;
      if (action==='back') history.back();
      if (action==='forward') history.forward();
      if (action==='top'||action==='bottom') scrollTo({top:action==='top'?0:document.documentElement.scrollHeight,behavior:reduce.matches?'instant':'smooth'});
      show(false);
    });
    document.addEventListener('keydown',event=>{if(event.key==='Escape')show(false)});
  }

  for (const [key,label] of [['journey','journeyNote'],['version','versionNote'],['term','termPanel']]) {
    const controls=[...document.querySelectorAll('[data-'+key+']')];
    if (!controls.length) continue;
    const panels=[...controls[0].closest('.doctrine-lab').querySelectorAll('[data-'+label.replace(/[A-Z]/g,m=>'-'+m.toLowerCase())+']')];
    for (const control of controls) control.addEventListener('click',()=>{
      for (const button of controls) button.setAttribute('aria-pressed',String(button===control));
      for (const panel of panels) panel.hidden=panel.dataset[label]!==control.dataset[key];
    });
  }
  for (const guide of document.querySelectorAll('.guided-story')) {
    const button=guide.querySelector('[data-guide-play]');
    const items=[...guide.querySelectorAll('.story-stop')];
    let position=0,timer;
    const highlight=()=>{
      items.forEach((item,i)=>item.classList.toggle('is-current',i===position));
      position=(position+1)%items.length;
    };
    function stop() {
      clearInterval(timer);
      timer=undefined;
      button.textContent='顺序演示';
      button.setAttribute('aria-pressed','false');
    }
    button?.addEventListener('click',()=>{
      if (timer) return stop();
      highlight();
      if (reduce.matches || document.body.classList.contains('motion-off')) return;
      timer=setInterval(highlight,6500);
      button.textContent='暂停演示';
      button.setAttribute('aria-pressed','true');
    });
    if (button && 'IntersectionObserver' in window) {
      new IntersectionObserver(([entry])=>{if(!entry.isIntersecting)stop()}).observe(guide);
    }
    document.addEventListener('visibilitychange',()=>{if(document.hidden&&timer)stop()});
  }
})();
