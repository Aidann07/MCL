// Drawer + search controls (keyboard friendly)
(function(){
  const drawer = document.getElementById('drawer');
  const menuBtn = document.getElementById('menuBtn');
  const closeDrawer = document.getElementById('closeDrawer');
  const backdrop = document.getElementById('drawerBackdrop');

  const searchbar = document.getElementById('searchbar');
  const searchBtn = document.getElementById('searchBtn');
  const closeSearch = document.getElementById('closeSearch');

  function openDrawer(){
    if(!drawer) return;
    drawer.classList.add('is-open');
    drawer.setAttribute('aria-hidden','false');
    backdrop?.setAttribute('aria-hidden','false');
    closeDrawer?.focus();
  }
  function closeDrawerFn(){
    if(!drawer) return;
    drawer.classList.remove('is-open');
    drawer.setAttribute('aria-hidden','true');
    backdrop?.setAttribute('aria-hidden','true');
    menuBtn?.focus();
  }

  function openSearch(){
    if(!searchbar) return;
    searchbar.classList.add('is-open');
    searchbar.setAttribute('aria-hidden','false');
    const input = searchbar.querySelector('input');
    input?.focus();
  }
  function closeSearchFn(){
    if(!searchbar) return;
    searchbar.classList.remove('is-open');
    searchbar.setAttribute('aria-hidden','true');
    searchBtn?.focus();
  }

  menuBtn?.addEventListener('click', openDrawer);
  closeDrawer?.addEventListener('click', closeDrawerFn);
  backdrop?.addEventListener('click', closeDrawerFn);

  searchBtn?.addEventListener('click', () => {
    const open = searchbar?.classList.contains('is-open');
    if(open) closeSearchFn(); else openSearch();
  });
  closeSearch?.addEventListener('click', closeSearchFn);

  document.addEventListener('keydown', (e) => {
    if(e.key === 'Escape'){
      if(drawer?.classList.contains('is-open')) closeDrawerFn();
      if(searchbar?.classList.contains('is-open')) closeSearchFn();
    }
  });
  document.addEventListener('DOMContentLoaded', function() {
    const toggle = document.getElementById('genderToggle');
    const container = toggle.parentElement;

    toggle.addEventListener('click', function(e) {
        e.stopPropagation();
        container.classList.toggle('show');
    });

    // Мәзірден тыс жерді басқанда жабу
    document.addEventListener('click', function() {
        container.classList.remove('show');
    });
});
// Хабарламаларды (toasts) автоматты түрде өшіру
document.addEventListener('DOMContentLoaded', function() {
  const toasts = document.querySelectorAll('.toast');
  toasts.forEach(toast => {
    // 3 секундтан кейін (3000ms) жоюды бастау
    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transition = 'opacity 0.1s ease';
      
      // Анимация аяқталған соң элементті толық өшіру
      setTimeout(() => {
        toast.remove();
      }, 600);
    }, 3000);
  });
});


})();
