// The header starts as part of the pink picture and turns into the white bar once you scroll
const bar = document.querySelector('.top'), set = () => { const on = scrollY > 40; bar.classList.toggle('stuck', on); bar.classList.toggle('clear', !on); };
addEventListener('scroll', set, { passive: true }); set();
