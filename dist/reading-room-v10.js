(() => {
  const directory=document.getElementById('r8-directory');
  const region=directory?.querySelector('[data-r10-current]');
  const main=document.querySelector('main');
  if(!region||!main)return;
  let lastOpened;
  let pointerSelection;
  const titleOf = element => {
    const heading=element.querySelector(':scope > summary, :scope > h2, :scope > h3, :scope > h4, :scope > header h2, :scope > header h3');
    return heading?.textContent.trim() || element.getAttribute('aria-label') || '';
  };
  const shape = element => {
    if (!element?.id) return null;
    const title=titleOf(element);
    return title ? [element.id,title] : null;
  };
  const pageLinks = [...directory.querySelectorAll('nav a[href^="#"]')]
    .map(anchor=>[anchor.hash.slice(1),anchor.textContent.trim()]);
  const visible=element=>element?.getClientRects().length>0;
  const closeEnough=element=>{
    if(!visible(element))return false;
    const box=element.getBoundingClientRect();
    return box.bottom>0&&box.top<innerHeight;
  };
  function loadCurrent() {
    if(directory.hidden)return;
    const fromHash=document.getElementById(location.hash.slice(1));
    const context=closeEnough(lastOpened) ? lastOpened :
      (closeEnough(pointerSelection) ? pointerSelection : null) ||
      (closeEnough(fromHash)&&main.contains(fromHash) ? fromHash : null);
    const section=context?.closest('.r10-case, .r9-route, .r8-passage-group, .r10-dossier') ||
      context?.closest('section[id], article[id], details[id]');
    const title=document.createElement('strong');
    const items=[];
    if(section) {
      const first=shape(section);
      const active=shape(context);
      title.textContent=(active||first)?.[1] || main.querySelector('h1')?.textContent.trim() || '本页';
      if(active)items.push(active);
      if(first)items.push(first);
      items.push(...[...section.querySelectorAll('article[id],details[id],h3[id],h4[id],div[id]')]
        .map(shape).filter(Boolean));
      items.push(...pageLinks.filter(([id])=>section.contains(document.getElementById(id))));
    } else {
      title.textContent=main.querySelector('h1')?.textContent.trim() || '本页';
      items.push(...pageLinks.slice(0,8));
    }
    const result=document.createElement('ul');
    const seen=new Set();
    for(const [id,text] of items) {
      if (seen.has(id) || text.length>145) continue;
      seen.add(id);
      const item=document.createElement('li');
      const link=document.createElement('a');
      link.href='#'+encodeURIComponent(id);
      link.textContent=text;
      item.append(link);
      result.append(item);
      if(seen.size===10)break;
    }
    region.replaceChildren(title,result);
    region.hidden=!seen.size;
  }
  main.addEventListener('toggle',event=>{
    const target=event.target;
    if(target instanceof HTMLDetailsElement && target.id) {
      if(target.open && (target===pointerSelection || !lastOpened))lastOpened=target;
      if(!target.open && target===lastOpened)lastOpened=undefined;
      loadCurrent();
    }
  },true);
  main.addEventListener('click',event=>{
    const summary=event.target.closest('summary');
    if(summary?.parentElement.id) {
      pointerSelection=summary.parentElement;
      return;
    }
    const anchor=event.target.closest('a[href^="#"]');
    if(anchor) {
      pointerSelection=document.getElementById(anchor.hash.slice(1));
      lastOpened=undefined;
    }
  });
  addEventListener('hashchange',()=>{
    lastOpened=undefined;
    pointerSelection=undefined;
    loadCurrent();
    requestAnimationFrame(loadCurrent);
  });
  new MutationObserver(loadCurrent).observe(directory,{attributes:true,attributeFilter:['hidden']});
})();
