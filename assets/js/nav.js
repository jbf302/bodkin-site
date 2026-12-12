(() => {
  const nav = document.querySelector('.site-nav');
  const btn = nav && nav.querySelector('.nav-toggle');
  const menu = nav && nav.querySelector('#site-nav-menu');
  if (!nav || !btn || !menu) return;

  nav.classList.add('nav-ready');

  const setOpen = (open, returnFocus) => {
    btn.setAttribute('aria-expanded', String(open));
    if (!open && returnFocus) btn.focus();
  };

  btn.addEventListener('click', () => {
    setOpen(btn.getAttribute('aria-expanded') !== 'true', false);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') {
      setOpen(false, true);
    }
  });

  document.addEventListener('click', (e) => {
    if (btn.getAttribute('aria-expanded') === 'true' && !nav.contains(e.target)) {
      setOpen(false, false);
    }
  });

  const desktopQuery = window.matchMedia('(min-width: 601px)');
  desktopQuery.addEventListener('change', (e) => {
    if (e.matches) setOpen(false, false);
  });
})();
