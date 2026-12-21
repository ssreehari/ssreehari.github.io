document.addEventListener('DOMContentLoaded', function () {
  const html = document.documentElement;

  // Ask before printing. If the visitor still wants paper, show the white print version first.
  const dlg = document.getElementById('print-ask');
  const no = document.getElementById('print-no');
  let lastFocus = null;
  const ask = () => {
    if (html.classList.contains('paper')) { try { window.print(); } catch (e) {} return; }
    lastFocus = document.activeElement;
    dlg.classList.add('open');
    no.focus();
  };
  const close = () => { dlg.classList.remove('open'); if (lastFocus) lastFocus.focus(); };
  document.querySelectorAll('.print-it').forEach(b => b.addEventListener('click', ask));
  no.addEventListener('click', close);
  document.getElementById('print-yes').addEventListener('click', () => {
    dlg.classList.remove('open');
    html.classList.add('paper');
    window.scrollTo(0, 0);
    document.getElementById('paper-print').focus();
  });
  document.getElementById('paper-print').addEventListener('click', () => { try { window.print(); } catch (e) {} });
  document.getElementById('paper-back').addEventListener('click', () => html.classList.remove('paper'));
  dlg.addEventListener('click', e => { if (e.target === dlg) close(); });
  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'p' || e.key === 'P')) { e.preventDefault(); ask(); }
    else if (e.key === 'Escape' && dlg.classList.contains('open')) close();
  });

  // Smooth scrolling for in-page links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      const target = document.querySelector(this.getAttribute('href'));
      if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth', block: 'start' }); history.replaceState(null, '', this.getAttribute('href')); }
    });
  });

  // Photo gallery lightbox
  document.querySelectorAll('.photo-item img').forEach(img => {
    img.addEventListener('click', function () {
      const overlay = document.createElement('div');
      overlay.style.cssText = 'position:fixed;inset:0;background:rgba(0,0,0,.9);display:flex;align-items:center;justify-content:center;z-index:9999;cursor:pointer';
      const big = document.createElement('img');
      big.src = this.src;
      big.alt = this.alt;
      big.style.cssText = 'max-width:90%;max-height:90%;object-fit:contain';
      overlay.appendChild(big);
      document.body.appendChild(overlay);
      const shut = () => { overlay.remove(); document.removeEventListener('keydown', esc); };
      const esc = e => { if (e.key === 'Escape') shut(); };
      overlay.addEventListener('click', shut);
      document.addEventListener('keydown', esc);
    });
  });
});

// Dark or light background, and people or dog colors. Both choices are remembered.
{
  const d = document.documentElement;
  const labels = {
    theme: v => v === 'light' ? 'Switch to dark mode' : 'Switch to light mode',
    palette: v => v === 'dog' ? 'Switch to people view, with the red accent' : 'Switch to dog view, in colors a dog can see',
  };
  const other = { theme: { dark: 'light', light: 'dark' }, palette: { people: 'dog', dog: 'people' } };
  const sync = () => document.querySelectorAll('[data-toggle]').forEach(b => {
    const k = b.dataset.toggle, v = d.getAttribute('data-' + k);
    b.setAttribute('aria-label', labels[k](v)); b.title = labels[k](v);
  });
  document.querySelectorAll('[data-toggle]').forEach(b => b.addEventListener('click', () => {
    const k = b.dataset.toggle, v = other[k][d.getAttribute('data-' + k)] || Object.keys(other[k])[1];
    d.setAttribute('data-' + k, v);
    try { localStorage.setItem('cici-' + k, v); } catch (e) {}
    sync();
  }));
  sync();
}
