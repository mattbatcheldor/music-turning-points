function activateIndex(root) {
  const field = root.querySelector('input[type=search]');
  if (!field) return;
  const edition = root.querySelector('.f-edition');
  const country = root.querySelector('.f-country');
  const clear = root.querySelector('.clear');
  const entries = [...root.querySelectorAll('.track')];
  const params = new URLSearchParams(location.search);
  field.value = params.get('q') || '';
  edition.value = params.get('edition') || '';
  country.value = params.get('country') || '';
  function filter() {
    const query = field.value.trim().toLocaleLowerCase();
    let count = 0;
    for (const entry of entries) {
      entry.hidden = !entry.dataset.search.includes(query) ||
        (edition.value !== '' && entry.dataset.edition !== edition.value) ||
        (country.value !== '' && entry.dataset.country !== country.value);
      if (!entry.hidden) count++;
    }
    clear.hidden = !(query || edition.value || country.value);
    root.querySelector('.result').textContent = count
      ? count + (count === 1 ? ' case' : ' cases') + ' shown'
      : 'No cases match. Change your search, edition or country, or clear the filters.';
  }
  function reset() {
    field.value = ''; edition.value = ''; country.value = '';
    filter();
    field.focus();
  }
  field.addEventListener('input', filter);
  edition.addEventListener('change', filter);
  country.addEventListener('change', filter);
  clear.addEventListener('click', reset);
  root.querySelector('.filters').hidden = false;
  filter();
}
document.querySelectorAll('.archive-index').forEach(activateIndex);
