(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  for (const map of document.querySelectorAll('[data-reading-map]')) {
    const board = map.querySelector('.gt7-tiles');
    const buttons = [...map.querySelectorAll('[data-gt-view]')];
    const nodes = [...board.querySelectorAll('a')];
    function show(button) {
      const mode = button.dataset.gtView;
      board.dataset.mode = mode;
      for (const candidate of buttons) candidate.setAttribute('aria-pressed', String(candidate === button));
      nodes.forEach((node, index) => {
        const {short, title, key} = node.dataset;
        const label = {fit:short, titles:title, structure:short+' · '+title, story:(index+1)+' · '+title, keywords:key};
        node.querySelector('span').textContent = label[mode];
      });
      if (!reduce.matches && !document.body.classList.contains('motion-off')) {
        board.animate([{opacity:.65,transform:'translateY(3px)'},{opacity:1,transform:'none'}],{duration:145});
      }
    }
    const controls = map.querySelector('.gt7-modes');
    controls.addEventListener('click', e => {
      const selected = e.target.closest('[data-gt-view]');
      if (selected) show(selected);
    });
    controls.addEventListener('keydown', e => {
      const delta = {ArrowLeft:-1,ArrowRight:1}[e.key];
      if (!delta || !buttons.includes(e.target)) return;
      e.preventDefault();
      const next = buttons[(buttons.indexOf(e.target)+delta+buttons.length)%buttons.length];
      show(next);
      next.focus();
    });
  }

  const controls = document.querySelector('.gt7-depth');
  if (controls) {
    const tree = controls.parentElement;
    const branches = [...tree.querySelectorAll('details[data-level]')];
    const buttons = [...controls.querySelectorAll('button')];
    let depth = '1';
    function apply(level) {
      depth = level;
      for (const branch of branches) branch.open = level === 'all' || Number(branch.dataset.level) <= Number(level);
      for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.depth === level));
    }
    apply(depth);
    controls.addEventListener('click', e => {
      const button = e.target.closest('[data-depth]');
      if (button) apply(button.dataset.depth);
    });
    document.getElementById('lib-search')?.addEventListener('input', e => {
      const searching = Boolean(e.target.value.trim());
      for (const branch of branches) {
        branch.hidden = searching && !branch.querySelector('a:not([hidden])');
        if (searching) branch.open = !branch.hidden;
      }
      if (!searching) apply(depth);
    });
  }
})();
