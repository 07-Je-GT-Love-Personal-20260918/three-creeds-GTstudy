(() => {
  const directory = document.querySelector('#r8-directory');
  if (directory) {
    const levels = [...directory.querySelectorAll('[data-r9-toc-level]')];
    const groups = [...directory.querySelectorAll('nav > details')];
    const branches = [...directory.querySelectorAll('[data-r9-branch]')];
    const chapterGroup = branches[0]?.parentElement;
    const chapterLinks = new Map();
    directory.querySelectorAll('nav a[href^="#"]').forEach(link => {
      const id = link.getAttribute('href').slice(1);
      const section = document.getElementById(id);
      if (section && !chapterLinks.has(section)) chapterLinks.set(section,link);
    });
    function setLevel(level) {
      for (const group of groups) {
        group.open = level === 'all' || (level === 'chapters' && (group === chapterGroup || group === groups[1]));
      }
      for (const branch of branches) branch.open = level === 'all';
      for (const button of levels) button.setAttribute('aria-pressed',String(button.dataset.r9TocLevel === level));
    }
    levels.forEach(button => button.addEventListener('click',() => setLevel(button.dataset.r9TocLevel)));
    let active;
    function locate(section) {
      const next = chapterLinks.get(section);
      if (!next || next === active) return;
      active?.removeAttribute('aria-current');
      active?.closest('[data-r9-branch]')?.querySelector('summary').removeAttribute('data-r9-current');
      next.setAttribute('aria-current','location');
      next.closest('[data-r9-branch]')?.querySelector('summary').setAttribute('data-r9-current','');
      active = next;
    }
    function locateHash() {
      const target = document.getElementById(location.hash.slice(1));
      if (target) locate(target);
    }
    locateHash();
    addEventListener('hashchange',locateHash);
    if (chapterLinks.size && 'IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        for (const entry of entries) if (entry.isIntersecting) locate(entry.target);
      },{rootMargin:'-18% 0px -72% 0px'});
      for (const target of chapterLinks.keys()) observer.observe(target);
    }
  }
  document.querySelectorAll('.r9-trail').forEach(trail => {
    trail.hidden = false;
    let active;
    trail.addEventListener('click', event => {
      const button = event.target.closest('button[data-r9-step]');
      if (!button) return;
      const section = document.getElementById(button.dataset.r9Step);
      const previous = active && document.getElementById(active.dataset.r9Step);
      previous?.removeAttribute('data-r9-selected');
      active?.setAttribute('aria-pressed','false');
      button.setAttribute('aria-pressed','true');
      section.setAttribute('data-r9-selected','');
      active = button;
      section.focus({preventScroll:true});
      section.scrollIntoView({block:'start'});
    });
  });
})();
