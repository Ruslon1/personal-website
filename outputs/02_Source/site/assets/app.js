// Progressive enhancement only: the page is fully usable without JavaScript.
// No visitor data is stored or sent anywhere.
const root = document.documentElement;
const menu = document.querySelector('.menu-toggle');
const navigation = document.querySelector('.main-nav');
root.classList.add('has-js');

if (menu && navigation) {
  menu.hidden = false;

  const setMenu = (open, returnFocus = false) => {
    menu.setAttribute('aria-expanded', String(open));
    menu.querySelector('.menu-label').textContent = open ? menu.dataset.closeLabel : menu.dataset.openLabel;
    navigation.classList.toggle('is-open', open);
    if (!open && returnFocus) menu.focus();
  };

  menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));

  navigation.addEventListener('click', (event) => {
    const link = event.target.closest('a');
    if (!link) return;
    setMenu(false);
    const target = document.querySelector(link.hash);
    if (target) {
      target.tabIndex = -1;
      target.focus({ preventScroll: true });
    }
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') setMenu(false, true);
  });

  document.addEventListener('click', (event) => {
    if (!navigation.contains(event.target) && !menu.contains(event.target)) setMenu(false);
  });

  window.matchMedia('(min-width: 1101px)').addEventListener('change', () => setMenu(false));
}

// Keep the current section when switching language.
function updateLanguageLinks() {
  document.querySelectorAll('[data-language]').forEach((link) => {
    link.hash = window.location.hash;
  });
}
window.addEventListener('hashchange', updateLanguageLinks);
updateLanguageLinks();

// Highlight the navigation item of the visible section and reveal content softly.
if ('IntersectionObserver' in window) {
  const links = new Map([...document.querySelectorAll('.main-nav a')].map((a) => [a.hash.slice(1), a]));
  const sectionObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      links.forEach((a) => a.classList.remove('is-active'));
      const active = links.get(entry.target.id);
      if (active) active.classList.add('is-active');
      if (entry.target.id && history.replaceState && window.location.hash !== '#' + entry.target.id) {
        document.querySelectorAll('[data-language]').forEach((a) => { a.hash = entry.target.id; });
      }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  document.querySelectorAll('main section[id]').forEach((section) => sectionObserver.observe(section));

  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        revealObserver.unobserve(entry.target);
      }
    });
  }, { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.section-heading, .card, .course, .project, .job, .repo-list li, .timeline-item').forEach((element) => {
    element.classList.add('reveal');
    revealObserver.observe(element);
  });
}
