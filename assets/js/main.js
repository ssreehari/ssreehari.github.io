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

// Publications: buttons that open and close the Key idea, Applications and Cite panels
document.querySelectorAll('.pub .pill[aria-controls]').forEach(btn => {
  btn.addEventListener('click', () => {
    const panel = document.getElementById(btn.getAttribute('aria-controls'));
    const open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', String(!open));
    panel.hidden = open;
  });
});
document.querySelectorAll('.copy-bib').forEach(btn => {
  btn.addEventListener('click', async () => {
    const text = btn.parentElement.querySelector('code').textContent;
    try { await navigator.clipboard.writeText(text); btn.textContent = 'Copied'; }
    catch (e) { const r = document.createRange(); r.selectNodeContents(btn.parentElement.querySelector('code')); const s = getSelection(); s.removeAllRanges(); s.addRange(r); btn.textContent = 'Selected. Copy it now'; }
    setTimeout(() => { btn.textContent = 'Copy BibTeX'; }, 2000);
  });
});

// On a phone, the main menu can be wider than the screen. Show the current tab.
document.querySelectorAll('.nav a[aria-current=page]').forEach(a => { const n = a.parentElement; if (n.scrollWidth > n.clientWidth) n.scrollLeft = a.offsetLeft - n.offsetLeft - (n.clientWidth - a.offsetWidth) / 2; });
