// Enhance static content without changing the language or storing visitor data.
const menu = document.querySelector('.menu-toggle');
const navigation = document.querySelector('.main-nav');

if (menu && navigation) {
  menu.hidden = false;
  document.documentElement.classList.add('has-js');

  function closeMenu(returnFocus = false) {
    menu.setAttribute('aria-expanded', 'false');
    menu.querySelector('.menu-label').textContent = menu.dataset.openLabel;
    navigation.classList.remove('is-open');
    if (returnFocus) menu.focus();
  }

  menu.addEventListener('click', () => {
    const opening = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(opening));
    menu.querySelector('.menu-label').textContent = opening
      ? menu.dataset.closeLabel : menu.dataset.openLabel;
    navigation.classList.toggle('is-open', opening);
  });

  navigation.addEventListener('click', (event) => {
    const link = event.target.closest('a');
    if (!link) return;
    closeMenu();
    const target = document.querySelector(link.hash);
    target.tabIndex = -1;
    target.focus({ preventScroll: true });
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      closeMenu(true);
    }
  });

  document.addEventListener('click', (event) => {
    if (!navigation.contains(event.target) && !menu.contains(event.target)) closeMenu();
  });

  window.matchMedia('(min-width: 1041px)').addEventListener('change', () => closeMenu());
}

function updateLanguageLinks() {
  document.querySelectorAll('[data-language]').forEach((link) => {
    link.hash = window.location.hash;
  });
}

window.addEventListener('hashchange', updateLanguageLinks);
updateLanguageLinks();
