const slideshow = document.querySelector('.huntsville-slideshow');
const photos = [...slideshow.querySelectorAll('figure')];
const controls = slideshow.querySelector('.slideshow-controls');
const count = controls.querySelector('.slideshow-count');
const autoplayButton = controls.querySelector('[data-autoplay]');
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
let currentPhoto = 0;
let playing = !motionPreference.matches;
let visible = false;
let hovered = false;
let timer;

function showPhoto(index) {
  currentPhoto = (index + photos.length) % photos.length;
  photos.forEach((photo, position) => {
    photo.hidden = position !== currentPhoto;
  });
  const position = String(currentPhoto + 1).padStart(2, '0');
  count.textContent = `${position} / ${photos.length}`;
}

function updateAutoplay() {
  clearInterval(timer);
  autoplayButton.setAttribute('aria-label', playing ? 'Pause slideshow' : 'Play slideshow');
  autoplayButton.firstElementChild.textContent = playing ? 'Ⅱ' : '▷';
  count.setAttribute('aria-live', playing ? 'off' : 'polite');
  if (playing && visible && !hovered && !document.hidden) {
    timer = setInterval(() => showPhoto(currentPhoto + 1), 6000);
  }
}

for (const button of controls.querySelectorAll('button[data-step]')) {
  button.addEventListener('click', () => {
    playing = false;
    updateAutoplay();
    showPhoto(currentPhoto + Number(button.dataset.step));
  });
}

autoplayButton.addEventListener('click', () => {
  playing = !playing;
  updateAutoplay();
});

motionPreference.addEventListener('change', () => {
  if (motionPreference.matches) {
    playing = false;
    updateAutoplay();
  }
});
slideshow.addEventListener('pointerenter', (event) => {
  if (event.pointerType === 'touch') return;
  hovered = true;
  updateAutoplay();
});
slideshow.addEventListener('pointerleave', () => {
  hovered = false;
  updateAutoplay();
});
document.addEventListener('visibilitychange', updateAutoplay);
const observer = new IntersectionObserver(([entry]) => {
  visible = entry.isIntersecting;
  updateAutoplay();
});
observer.observe(slideshow);

slideshow.classList.add('slideshow-ready');
showPhoto(currentPhoto);
updateAutoplay();
controls.hidden = false;
