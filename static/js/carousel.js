// Home runway carousel (auto + thumbnails)
(function(){
  const stage = document.getElementById('runwayStage');
  const thumbs = document.getElementById('runwayThumbs');
  const prevBtn = document.getElementById('prevSlide');
  const nextBtn = document.getElementById('nextSlide');
  const addForm = document.getElementById('addForm');

  if(!stage || !thumbs) return;

  const slides = [...stage.querySelectorAll('.runway__slide')];
  const thumbBtns = [...thumbs.querySelectorAll('.thumb')];

  let idx = 0;
  let timer = null;

  function setActive(i){
    idx = (i + slides.length) % slides.length;
    slides.forEach((s, k) => s.classList.toggle('is-active', k === idx));
    thumbBtns.forEach((t, k) => t.classList.toggle('is-active', k === idx));

    // Update add-to-cart route (form action)
    const pid = slides[idx].dataset.pid;
    if(pid && addForm){
      addForm.action = `/cart/add/${pid}`;
    }
  }

  function next(){ setActive(idx + 1); }
  function prev(){ setActive(idx - 1); }

  function start(){
    stop();
    timer = setInterval(next, 2200);
  }
  function stop(){
    if(timer) clearInterval(timer);
    timer = null;
  }

  thumbBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const i = parseInt(btn.dataset.index || '0', 10);
      setActive(i);
      start();
    });
  });
  
  
  prevBtn?.addEventListener('click', () => { prev(); start(); });
  nextBtn?.addEventListener('click', () => { next(); start(); });

  // Pause on hover (visibility of system status)
  stage.addEventListener('mouseenter', stop);
  stage.addEventListener('mouseleave', start);

  setActive(0);
  start();
})();
