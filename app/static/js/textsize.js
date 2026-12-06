/* Transcript text size: the A- / A+ buttons above the transcript.

   The size is a percentage held in the `editor_text_size` setting (Settings >
   Accessibility and display), so it is the same in every transcript and survives
   a restart. The page applies it through the --editor-text-scale custom
   property; the setting is saved shortly after the last click. */
(() => {
  'use strict';
  const smaller = document.getElementById('text-smaller');
  const larger = document.getElementById('text-larger');
  const readout = document.getElementById('text-size-value');
  if (!smaller || !larger || !readout) return;

  const MIN = 80, MAX = 200, STEP = 10;
  let size = parseInt(readout.textContent, 10) || 100;

  const save = LS.debounce(() => {
    LS.post('/api/settings', { values: { editor_text_size: size } }).catch(() => {
      LS.toast('The text size could not be saved; it applies until you leave this page.', 'warn');
    });
  }, 600);

  function apply(next) {
    size = Math.max(MIN, Math.min(MAX, next));
    document.body.style.setProperty('--editor-text-scale', String(size / 100));
    readout.textContent = `${size}%`;
    smaller.disabled = size <= MIN;
    larger.disabled = size >= MAX;
  }

  smaller.addEventListener('click', () => { apply(size - STEP); save(); });
  larger.addEventListener('click', () => { apply(size + STEP); save(); });
  apply(size);
})();
