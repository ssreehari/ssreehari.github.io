// Ask before printing. If the visitor still wants paper, show the white
// print version first, then print from there.
{
  const root = document.documentElement;
  const dlg = document.getElementById('print-ask');
  const yes = document.getElementById('print-yes');
  const no = document.getElementById('print-no');
  let lastFocus = null;

  const ask = () => {
    if (root.classList.contains('paper')) { window.print(); return; }
    lastFocus = document.activeElement;
    dlg.classList.add('open');
    no.focus();
  };
  const close = () => {
    dlg.classList.remove('open');
    if (lastFocus) lastFocus.focus();
  };
  const paper = () => {
    dlg.classList.remove('open');
    root.classList.add('paper');
    window.scrollTo(0, 0);
    document.getElementById('paper-print').focus();
  };
  const screenView = () => root.classList.remove('paper');

  document.querySelectorAll('.print-it').forEach(b => b.addEventListener('click', ask));
  yes.addEventListener('click', paper);
  no.addEventListener('click', close);
  document.getElementById('paper-print').addEventListener('click', () => {
    try { window.print(); } catch (e) {}
  });
  document.getElementById('paper-back').addEventListener('click', screenView);
  dlg.addEventListener('click', e => { if (e.target === dlg) close(); });

  addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'p' || e.key === 'P')) {
      e.preventDefault();
      ask();
    } else if (e.key === 'Escape' && dlg.classList.contains('open')) {
      close();
    }
  });
}

// Light or dark background. We switch by sunrise and sunset (see daylight.js), and the button changes the mode until the next switch.
{
  const d = document.documentElement;
  const labels = {
    theme: v => v === 'light' ? 'Switch to dark mode' : 'Switch to light mode',
  };
  const other = { theme: { dark: 'light', light: 'dark' } };
  const sync = () => document.querySelectorAll('[data-toggle]').forEach(b => {
    const k = b.dataset.toggle, v = d.getAttribute('data-' + k);
    b.setAttribute('aria-label', labels[k](v)); b.title = labels[k](v);
  });
  document.querySelectorAll('[data-toggle]').forEach(b => b.addEventListener('click', () => {
    const k = b.dataset.toggle, v = other[k][d.getAttribute('data-' + k)] || Object.keys(other[k])[1];
    if (window.daylight) window.daylight.set(v); else d.setAttribute('data-' + k, v);
    sync();
  }));
  document.addEventListener('themechange', sync);
  sync();
}

/* On a phone, scroll the menu so that the current tab is in view. */
(function(){var n=document.querySelector('.nav'),a=n&&n.querySelector('[aria-current=page]');
if(a&&n.scrollWidth>n.clientWidth)n.scrollLeft+=a.getBoundingClientRect().left-n.getBoundingClientRect().left-(n.clientWidth-a.offsetWidth)/2})();
