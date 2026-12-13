// Elements Lab cards 16 (locator lab) and 17 (field traps).
// Used by Robot Workbook exercises 3.7 and 5.5. The awkward parts are deliberate — do not "fix" them:
// see docs/instructor/robot-workbook-keys.md before changing anything here.
(() => {
  const $ = (id) => document.getElementById(id);
  const rnd = () => Math.random().toString(16).slice(2, 8);

  // ---------- 16. Locator lab ----------
  // Labels keep a trailing space on purpose (like many UI libraries render them).
  const FIELDS = [
    ['Customer no. ', 'text'], ['Account no. ', 'text'], ['Account status ', 'select'],
    ['Account status date ', 'date'], ['Amount ', 'text'], ['Amount due ', 'text'],
  ];
  const READONLY = [['Branch', 'Head office'], ['Note', 'Amount due is recalculated every night']];
  const ACCOUNTS = [
    ['100-200-1', 'Ann Lee', 'Active', '2026-11-02', '1,250.00'],
    ['100-200-2', 'Ben Park', 'Active - review', '2026-10-15', '0.00'],
    ['100-200-10', 'Dao Rattana', 'Active', '2026-09-30', '980.50'],
    ['100-200-11', 'Ann Lee', 'Dormant', '2026-08-01', '75.00'],
    ['100-200-3', 'Chai Somboon', 'Closed', '2026-07-20', '0.00'],
  ];
  const MENU = [
    ['Customers', [['Customer search', ['By name', 'By phone']], 'New customer']],
    ['Loans', ['Loan list', 'Repayments']],
  ];

  const stamp = (html) => {
    // Every element with data-v gets a fresh scoped attribute per render, like a framework build does.
    const v = `data-v-${rnd()}`;
    return html.replaceAll('data-v', v);
  };
  const formItem = ([label, type]) => {
    const control = type === 'select'
      ? `<select id="ll-${rnd()}"><option></option><option>Active</option><option>Dormant</option><option>Closed</option></select>`
      : `<input id="ll-${rnd()}" type="${type}" autocomplete="off">`;
    return `<div class="ll-item" data-v><span class="ll-label">${label}</span><div class="ll-control">${control}</div></div>`;
  };
  const readonlyItem = ([label, value]) =>
    `<div class="ll-item ll-readonly" data-v><span class="ll-label">${label}</span><span class="ll-value">${value}</span></div>`;
  const menuNode = (node) => {
    if (typeof node === 'string') return `<li class="ll-leaf" data-v><span>${node}</span></li>`;
    const [title, children] = node;
    return `<li class="ll-sub" data-v><div class="ll-sub-title"><span>${title}</span></div>`
      + `<ul class="hidden">${children.map(menuNode).join('')}</ul></li>`;
  };

  function renderLocatorLab() {
    $('ll-root').innerHTML = stamp(`
      <div class="ll-layout">
        <ul class="ll-menu" aria-label="Main menu">${MENU.map(menuNode).join('')}</ul>
        <div class="ll-main">
          <div class="ll-items">${FIELDS.map(formItem).join('')}${READONLY.map(readonlyItem).join('')}</div>
          <div class="ll-tabs" role="tablist">
            <div role="tab" aria-selected="true" data-v><span class="ll-tab-strong">Loan</span> details</div>
            <div role="tab" aria-selected="false" data-v>Payments</div>
            <div role="tab" aria-selected="false" data-v>Payment schedule</div>
          </div>
          <div class="ll-panel" role="tabpanel">Panel: Loan details</div>
          <table class="ll-table"><thead><tr><th>Account no.</th><th>Holder</th><th>Status</th><th>Status changed</th>
            <th class="right-align">Amount due</th><th>Action</th></tr></thead>
            <tbody>${ACCOUNTS.map((a) => `<tr data-v>${a.map((c, i) => `<td${i === 4 ? ' class="right-align"' : ''}>${c}</td>`).join('')}`
              + '<td><button class="btn small" type="button">Details</button></td></tr>').join('')}</tbody></table>
        </div>
      </div>
      <div class="modal-backdrop hidden" id="ll-dialog"><div class="modal" role="dialog" aria-label="Quick search">
        <h3>Quick search</h3><div id="ll-dialog-body"></div>
        <p><button class="btn" type="button" id="ll-dialog-close">Close</button></p></div></div>`);
  }

  $('ll-root').addEventListener('click', (e) => {
    const title = e.target.closest('.ll-sub-title');
    if (title) { title.nextElementSibling.classList.toggle('hidden'); return; } // a second click collapses
    const leaf = e.target.closest('.ll-leaf');
    if (leaf) { $('ll-result').textContent = `Opened: ${leaf.textContent.trim()}`; return; }
    const tab = e.target.closest('[role="tab"]');
    if (tab) {
      tab.parentElement.querySelectorAll('[role="tab"]').forEach((t) => t.setAttribute('aria-selected', String(t === tab)));
      $('ll-root').querySelector('.ll-panel').textContent = `Panel: ${tab.textContent.trim()}`;
      return;
    }
    const btn = e.target.closest('.ll-table button');
    if (btn) {
      const cells = btn.closest('tr').querySelectorAll('td');
      $('ll-result').textContent = `Details: ${cells[0].textContent} (${cells[1].textContent})`;
      return;
    }
    if (e.target.id === 'll-dialog-close') { $('ll-dialog-body').innerHTML = ''; $('ll-dialog').classList.add('hidden'); }
  });
  $('ll-rerender').onclick = () => { renderLocatorLab(); $('ll-result').textContent = '-'; };
  // The dialog's form item exists only while the dialog is open, so the same XPath finds 1 match
  // with the dialog closed and 2 with it open.
  $('ll-open-dialog').onclick = () => {
    $('ll-dialog-body').innerHTML = stamp(formItem(['Customer no. ', 'text']));
    $('ll-dialog').classList.remove('hidden');
  };
  renderLocatorLab();

  // ---------- 17. Field traps ----------
  const ORDERS = [
    ['C001', 'O-1001', '450.00'], ['C001', 'O-1002', '1,200.00'], ['C002', 'O-2001', '89.00'],
    ['C003', 'O-3001', '15.00'], ['C003', 'O-3002', '760.00'], ['C003', 'O-3003', '99.00'],
  ];
  const GROUPS = { General: ['Profile', 'Settings'], Orders: ['Open', 'Shipped'], Stock: ['Levels', 'Moves'],
    Suppliers: ['List', 'Contacts'], Reports: ['Daily', 'Monthly', 'Yearly'] };

  $('ft-root').innerHTML = `
    <div class="row ft-form">
      <div class="field"><label for="ft-customer">Customer no.</label><input id="ft-customer" autocomplete="off"></div>
      <div class="field"><label for="ft-order">Order no.</label><input id="ft-order" autocomplete="off"></div>
      <button class="btn primary" type="button" id="ft-search">Search</button>
      <label class="ft-check"><input type="checkbox" id="ft-expire"> Simulate expired session</label>
    </div>
    <div class="ft-results" id="ft-results" aria-busy="false">
      <div class="ft-mask hidden" id="ft-mask"><div class="spinner"></div></div>
      <table id="ft-table"><thead><tr><th>Customer no.</th><th>Order no.</th><th class="right-align">Total</th></tr></thead><tbody></tbody></table>
      <p class="hint" id="ft-info">No search yet</p>
    </div>
    <div class="ft-layout">
      <div class="ft-sidebar" id="ft-sidebar" aria-label="Back-office menu">
        ${Object.entries(GROUPS).map(([g, items]) => `<div class="ft-group"><button class="ft-group-title" type="button">${g}</button>`
          + `<ul class="hidden">${items.map((i) => `<li><button class="ft-leaf" type="button">${i}</button></li>`).join('')}</ul></div>`).join('')}
      </div>
      <p>Opened: <output id="ft-opened">-</output></p>
    </div>
    <div class="modal-backdrop ft-backdrop hidden" id="ft-dialog"><div class="modal" role="alertdialog" aria-labelledby="ft-dialog-title">
      <h3 id="ft-dialog-title">Error</h3><p>Code: <strong id="ft-dialog-code"></strong></p><p id="ft-dialog-text"></p>
      <button class="btn primary" type="button" id="ft-dialog-ok">OK</button></div></div>`;

  const showError = (code, text) => {
    $('ft-dialog-code').textContent = code;
    $('ft-dialog-text').textContent = text;
    $('ft-dialog').classList.remove('hidden', 'ft-fading');
  };
  $('ft-search').onclick = () => {
    // The form is never cleared: whatever is still in a field filters the next search too.
    const customer = $('ft-customer').value.trim();
    const order = $('ft-order').value.trim();
    const body = $('ft-table').tBodies[0];
    // The mask appears ~80 ms AFTER the click, like a framework that mounts it on the next tick.
    setTimeout(() => {
      $('ft-mask').classList.remove('hidden');
      $('ft-results').setAttribute('aria-busy', 'true');
      body.innerHTML = '';
      $('ft-info').textContent = 'Loading…';
    }, 80);
    setTimeout(() => {
      $('ft-mask').classList.add('hidden');
      $('ft-results').setAttribute('aria-busy', 'false');
      if ($('ft-expire').checked) {
        $('ft-info').textContent = 'Search failed';
        showError('E-SESSION', 'Session expired. Please sign in again.');
        return;
      }
      const rows = ORDERS.filter(([c, o]) => (!customer || c === customer) && (!order || o === order));
      body.innerHTML = rows.map((r) => `<tr>${r.map((c, i) => `<td${i === 2 ? ' class="right-align"' : ''}>${c}</td>`).join('')}</tr>`).join('');
      $('ft-info').textContent = `${rows.length} result(s)`;
      if (!rows.length) showError('E-NODATA', 'No matching records.');
    }, 1000);
  };
  $('ft-dialog-ok').onclick = () => {
    // The dialog box disappears at once (a screenshot taken after OK shows no dialog); the backdrop fades for 0.6 s.
    $('ft-dialog').classList.add('ft-fading');
    setTimeout(() => $('ft-dialog').classList.add('hidden'), 600);
  };
  $('ft-sidebar').addEventListener('click', (e) => {
    if (e.target.classList.contains('ft-group-title')) e.target.nextElementSibling.classList.toggle('hidden');
    if (e.target.classList.contains('ft-leaf')) {
      $('ft-opened').textContent = `${e.target.closest('.ft-group').firstElementChild.textContent} / ${e.target.textContent}`;
    }
  });
})();
