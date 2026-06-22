document.addEventListener('DOMContentLoaded', () => {
  const grid = document.getElementById('portGrid');
  if (!grid) return;
  const cards = Array.from(grid.querySelectorAll('.proj'));
  const filters = document.querySelectorAll('.filt-btn');
  const search = document.getElementById('portSearch');
  let activeFilter = 'all', term = '';
  function apply() {
    cards.forEach(c => {
      const catOk = activeFilter === 'all' || c.dataset.category === activeFilter;
      const srchOk = !term || c.querySelector('h3').textContent.toLowerCase().includes(term) || c.querySelector('p').textContent.toLowerCase().includes(term);
      c.classList.toggle('hidden', !(catOk && srchOk));
    });
  }
  filters.forEach(b => b.addEventListener('click', () => {
    filters.forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    activeFilter = b.dataset.filter;
    apply();
  }));
  search?.addEventListener('input', e => { term = e.target.value.toLowerCase().trim(); apply(); });
});
