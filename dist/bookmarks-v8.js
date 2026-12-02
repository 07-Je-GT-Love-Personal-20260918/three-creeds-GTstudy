(() => {
  const paths = JSON.parse(document.getElementById('r8-bookmarks').textContent);
  function follow() {
    let key;
    try { key = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    if (Object.hasOwn(paths,key)) location.replace(paths[key]);
  }
  follow();
  addEventListener('hashchange',follow);
})();
