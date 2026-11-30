(() => {
  const panel = document.getElementById('scripture-panel');
  const frame = document.getElementById('scripture-frame');
  const title = document.getElementById('scripture-title');
  const source = document.getElementById('scripture-source');
  const publisher = document.getElementById('scripture-hkbs');
  const choices = document.getElementById('scripture-choices');
  let active;
  function close(restoreFocus = false) {
    if (!active) return;
    const trigger = active;
    trigger.setAttribute('aria-expanded', 'false');
    active = null;
    panel.hidden = true;
    frame.removeAttribute('src');
    if (restoreFocus && trigger.isConnected) trigger.focus({preventScroll:true});
  }
  function display(link, chapter) {
    const {book, fhlBook, firstverse, lastverse} = link.dataset;
    const firstChapter = Number(link.dataset.chapter);
    const lastChapter = Number(link.dataset.endchapter);
    const firstVerse = chapter === firstChapter && firstverse ? firstverse : '1';
    const url = new URL('https://bible.fhl.net/new/read.php');
    url.search = new URLSearchParams({TABFLAG:'0', VERSION:'rcuv', chap:chapter, chineses:fhlBook});
    if (firstverse && chapter === lastChapter) {
      url.searchParams.set('sec', firstVerse === lastverse ? firstVerse : firstVerse + '-' + lastverse);
    } else if (firstverse && chapter === firstChapter) {
      // The reader clips the upper bound to the last verse of the chapter.
      url.searchParams.set('sec', firstVerse + '-999');
    }
    url.hash = chapter + ':' + firstVerse;
    source.href = url.href;
    publisher.href = 'https://rcuv.hkbs.org.hk/RCUV2/' + book + '/' + chapter + '/';
    frame.src = url.href;
    for (const button of choices.children) button.setAttribute('aria-pressed', Number(button.dataset.chapter) === chapter);
  }
  function open(link) {
    close();
    active = link;
    link.setAttribute('aria-expanded', 'true');
    title.textContent = link.textContent;
    const start = Number(link.dataset.chapter);
    const end = Number(link.dataset.endchapter);
    choices.replaceChildren();
    for (let chapter = start; end > start && chapter <= end; chapter++) {
      const button = document.createElement('button');
      button.type = 'button';
      button.dataset.chapter = chapter;
      button.textContent = '第 ' + chapter + ' 章';
      button.onclick = () => display(link, chapter);
      choices.append(button);
    }
    choices.hidden = !choices.children.length;
    panel.classList.toggle('scripture-panel-top',link.getBoundingClientRect().top>innerHeight/2);
    panel.hidden = false;
    display(link, start);
    title.focus({preventScroll:true});
  }
  document.addEventListener('click', event => {
    const link = event.target.closest('a.scripture-ref[data-book]');
    if (!link || event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (active === link) close(true);
    else open(link);
  });
  document.getElementById('scripture-close').onclick = () => close(true);
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && active) close(true);
  });
  addEventListener('pagehide', () => close());
})();

