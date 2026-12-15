const find = id => document.getElementById(id);
const cards = Array.from(document.querySelectorAll('.paper-card'));
const searchable = cards.map(card => card.textContent.toLowerCase());
function filterCards() {
  let count = 0;
  const text = find('query').value.trim().toLowerCase();
  cards.forEach((card, index) => {
    card.hidden = !searchable[index].includes(text) ||
      (find('family').value && card.dataset.family !== find('family').value) ||
      (find('recent').checked && card.dataset.recent !== '1');
    if (!card.hidden) count++;
  });
  find('count').textContent = '显示 ' + count + ' / ' + cards.length + ' 篇';
}
function compare() {
  const selections = ['left','right'].map(id => find(find(id).value));
  const grid = document.createElement('table');
  const head = grid.createTHead().insertRow();
  ['比较条件', ...selections.map(card => card.querySelector('summary b').textContent)].forEach(title => {
    const th = document.createElement('th');
    th.textContent = title;
    head.append(th);
  });
  const body = grid.createTBody();
  for (const first of selections[0].querySelectorAll('[data-field]')) {
    const row = body.insertRow();
    row.insertCell().textContent = first.dataset.label;
    for (const card of selections) {
      row.insertCell().append(card.querySelector('[data-field="'+first.dataset.field+'"] > div').cloneNode(true));
    }
  }
  find('paired').className = 'scroll';
  find('paired').replaceChildren(grid);
}
function showLinkedCard() {
  const card = find(location.hash.slice(1));
  if (!card || !card.classList.contains('paper-card')) return;
  if (card.hidden) {
    find('query').value = '';
    find('family').value = '';
    find('recent').checked = false;
    filterCards();
  }
  card.open = true;
  card.scrollIntoView();
}
find('left').value='paper-2607.06403';
find('right').value='paper-groot-n17';
for (const id of ['left','right']) find(id).addEventListener('change',compare);
find('query').addEventListener('input',filterCards);
for (const id of ['family','recent']) find(id).addEventListener('change',filterCards);
if (matchMedia('(max-width:740px)').matches) find('toc').open=false;
window.addEventListener('hashchange',showLinkedCard);
filterCards();
compare();
showLinkedCard();

document.querySelectorAll('.presets button').forEach(button => {
  button.addEventListener('click', () => {
    find('left').value = button.dataset.left;
    find('right').value = button.dataset.right;
    compare();
  });
});