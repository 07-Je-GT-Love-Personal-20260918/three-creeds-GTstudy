(() => {
  for(const button of document.querySelectorAll('[data-r11-print]')){
    button.hidden=false;
    button.addEventListener('click',()=>window.print());
  }
  const map=document.getElementById('read-structure');
  if(!map)return;
  const links=[...map.querySelectorAll('.r11-meter a')];
  const stops=links.map(a=>document.getElementById(a.hash.slice(1)));
  function choose(){
    const wanted=document.getElementById(location.hash.slice(1));
    const index=wanted?stops.findLastIndex(stop=>stop===wanted||Boolean(stop.compareDocumentPosition(wanted)&Node.DOCUMENT_POSITION_FOLLOWING)):0;
    for(const link of map.querySelectorAll('a')){
      if(links[Math.max(index,0)]?.hash===link.hash)link.setAttribute('aria-current','location');
      else link.removeAttribute('aria-current');
    }
  }
  choose();
  addEventListener('hashchange',choose);
})();
