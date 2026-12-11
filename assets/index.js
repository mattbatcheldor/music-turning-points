function activateIndex(root) {
  const field = root.querySelector('input[type=search]');
  if (!field) return;
  const country = root.querySelector('select');
  const entries = [...root.querySelectorAll('.track')];
  function filter() {
    const query = field.value.trim().toLocaleLowerCase();
    let count = 0;
    for (const entry of entries) {
      entry.hidden = !entry.dataset.search.includes(query) ||
        (country.value !== '' && entry.dataset.country !== country.value);
      if (!entry.hidden) count++;
    }
    root.querySelector('.result').textContent = count ? count + (count === 1 ? ' case' : ' cases') : 'No cases match. Change your search or country.';
  }
  field.addEventListener('input', filter);
  country.addEventListener('change', filter);
  filter();
}
document.querySelectorAll('.archive-index').forEach(activateIndex);
