(() => {
  document.querySelectorAll('.impression-preview').forEach(preview => {
    const more = preview.querySelector('.gallery-more');
    const extra = Array.from(preview.querySelectorAll('.gallery-extra'));
    if (!more || !extra.length) return;
    extra.forEach(item => { item.hidden = true; });
    more.hidden = false;
    more.addEventListener('click', () => {
      const remaining = extra.filter(item => item.hidden);
      remaining.slice(0, 3).forEach(item => { item.hidden = false; });
      more.setAttribute('aria-expanded', 'true');
      if (remaining.length <= 3) {
        more.hidden = true;
        const last = extra[extra.length - 1].querySelector('a');
        if (last) last.focus();
      }
    });
  });
  const viewer = document.querySelector('.photo-viewer');
  const links = Array.from(document.querySelectorAll('.impression-photo'));
  if (!viewer || !viewer.showModal || !links.length) return;
  const image = viewer.querySelector('.viewer-image');
  const count = viewer.querySelector('.viewer-count');
  const previous = viewer.querySelector('.viewer-prev');
  const next = viewer.querySelector('.viewer-next');
  const close = viewer.querySelector('.viewer-close');
  let current = 0;
  let origin = null;
  const show = () => {
    const link = links[current];
    const thumb = link.querySelector('img');
    image.src = link.href;
    image.alt = thumb.alt;
    count.textContent = `Foto ${current + 1} van ${links.length}`;
    previous.disabled = current === 0;
    next.disabled = current === links.length - 1;
  };
  links.forEach((link, index) => link.addEventListener('click', event => {
    event.preventDefault();
    origin = link;
    current = index;
    show();
    viewer.showModal();
    close.focus();
  }));
  previous.addEventListener('click', () => { if (current > 0) { current--; show(); } });
  next.addEventListener('click', () => { if (current < links.length - 1) { current++; show(); } });
  close.addEventListener('click', () => viewer.close());
  viewer.addEventListener('close', () => { if (origin) origin.focus(); });
  viewer.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' && current > 0) { current--; show(); }
    if (event.key === 'ArrowRight' && current < links.length - 1) { current++; show(); }
  });
})();
