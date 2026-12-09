const video = document.querySelector('#iss-simulation-video');
const source = video.querySelector('source').dataset.src;
const speed = 1.5;

function setPlaybackSpeed() {
  if (video.playbackRate !== speed) video.playbackRate = speed;
}

video.defaultPlaybackRate = speed;
setPlaybackSpeed();
for (const event of ['loadedmetadata', 'play', 'seeked', 'ratechange']) {
  video.addEventListener(event, setPlaybackSpeed);
}

async function loadSimulation() {
  try {
    // Buffer the small clip so seeking does not depend on HTTP range support.
    const response = await fetch(source);
    if (!response.ok) throw new Error('Unable to buffer the simulation');
    const clip = await response.blob();
    video.src = URL.createObjectURL(new Blob([clip], { type: 'video/mp4' }));
  } catch {
    video.src = source;
  }
  video.play().catch(() => {
    // Native controls remain available if autoplay is blocked.
  });
}

loadSimulation();
