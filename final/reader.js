const searchControl = document.querySelector('#search-control');
const search = document.querySelector('#heading-search');
const emptyResults = document.querySelector('#empty-results');
const sections = [...document.querySelectorAll('.index-document')].map(section => ({
  section,
  groups: [...section.querySelectorAll('.index-group')].map(details => ({
    details,
    title: searchable(details.querySelector('summary').textContent),
    items: [...details.querySelectorAll('li')].map(element => ({
      element,
      title: searchable(element.textContent),
    })),
    wasOpen: details.open,
  })),
}));

function searchable(text) {
  return text.toLowerCase().normalize('NFD').replace(/\p{Diacritic}/gu, '').replace(/[’‘]/g, "'").replace(/[–—−]/g, '-');
}

let searching = false;
search.addEventListener('input', () => {
  const words = searchable(search.value.trim()).split(/\s+/).filter(Boolean);
  const active = words.length > 0;
  let found = false;
  for (const { section, groups } of sections) {
    let showSection = false;
    for (const group of groups) {
      if (active && !searching) group.wasOpen = group.details.open;
      let showGroup = false;
      for (const { element, title } of group.items) {
        const text = `${group.title} ${title}`;
        element.hidden = active && !words.every(word => text.includes(word));
        showGroup ||= !element.hidden;
      }
      group.details.hidden = !showGroup;
      if (active || searching) group.details.open = active ? showGroup : group.wasOpen;
      showSection ||= showGroup;
    }
    section.hidden = !showSection;
    found ||= showSection;
  }
  emptyResults.hidden = found;
  searching = active;
});
searchControl.hidden = false;

const zoom = document.querySelector('#zoom-toggle');
const sheets = [...document.querySelectorAll('.page-sheet')];
zoom.addEventListener('click', () => {
  const referenceY = Math.min(128, window.innerHeight / 3);
  const current = sheets.find(sheet => {
    const { top, bottom } = sheet.getBoundingClientRect();
    return top <= referenceY && bottom >= referenceY;
  });
  const before = current?.getBoundingClientRect();
  const enlarged = document.body.classList.toggle('enlarged');
  zoom.setAttribute('aria-pressed', String(enlarged));
  zoom.textContent = enlarged ? '适应屏幕' : '放大原页';
  if (before) {
    const fraction = (referenceY - before.top) / before.height;
    const after = current.getBoundingClientRect();
    window.scrollBy(0, after.top + after.height * fraction - referenceY);
  }
});
document.querySelector('#view-controls').hidden = false;
