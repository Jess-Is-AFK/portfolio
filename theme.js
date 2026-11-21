const THEME_KEY = 'ctp-theme-v5';

function getSavedTheme() {
  const params = new URLSearchParams(window.location.search);
  if (params.get('theme') === 'mocha' || params.get('theme') === 'latte') {
    return params.get('theme');
  }
  try {
    const stored = localStorage.getItem(THEME_KEY);
    if (stored === 'mocha' || stored === 'latte') return stored;
  } catch (e) {}
  if (window.name === 'ctp-mocha') return 'mocha';
  if (window.name === 'ctp-latte') return 'latte';
  return 'latte';
}

function saveTheme(theme) {
  try { localStorage.setItem(THEME_KEY, theme); } catch (e) {}
  window.name = 'ctp-' + theme;
}

function syncInternalLinks(theme) {
  document.querySelectorAll('a[href*=".html"]').forEach(link => {
    const rawHref = link.getAttribute('href');
    if (!rawHref || rawHref.startsWith('http') || rawHref.startsWith('#')) return;
    const [pathPart, hashPart] = rawHref.split('#');
    const baseHref = pathPart.split('?')[0];
    link.setAttribute('href', baseHref + '?theme=' + theme + (hashPart ? '#' + hashPart : ''));
  });
}

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  saveTheme(theme);
  const isMocha = theme === 'mocha';
  const ticker = document.getElementById('theme-ticker');
  const winLabel = document.getElementById('win-theme-label');
  if (ticker) ticker.textContent = isMocha ? 'CTP_MOCHA' : 'CTP_LATTE';
  if (winLabel) winLabel.textContent = isMocha ? 'Catppuccin Mocha' : 'Catppuccin Latte';
  syncInternalLinks(theme);
}

// Apply immediately on parse to prevent flash of unstyled theme
(function() {
  const initial = getSavedTheme();
  document.documentElement.setAttribute('data-theme', initial);
  saveTheme(initial);
})();

function toggleTheme() {
  const current = document.documentElement.getAttribute('data-theme');
  const next = current === 'mocha' ? 'latte' : 'mocha';
  applyTheme(next);
}

window.addEventListener('DOMContentLoaded', function() {
  applyTheme(document.documentElement.getAttribute('data-theme') || 'latte');
});
