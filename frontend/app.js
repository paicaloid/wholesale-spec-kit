const API = 'http://localhost:8000/api';
let state = { token: null, user: null, cart: [] };

function $(id){ return document.getElementById(id); }
function fmt(n){ return (Math.round(n*100)/100).toFixed(2); }

$('loginBtn').onclick = async () => {
  const pin = $('pin').value.trim();
  if (!pin) return;
  const res = await fetch(`${API}/auth/login-pin`, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({pin})});
  if (res.ok){
    const body = await res.json();
    state.token = body.token; state.user = body.user;
    $('userInfo').textContent = `${state.user.name} (${state.user.role})`;
    $('pin').value = '';
    $('barcode').focus();
    loadLowStock();
  } else {
    alert('Invalid PIN');
  }
};

$('addBtn').onclick = async () => {
  const q = $('query').value.trim();
  const barcode = $('barcode').value.trim();
  const url = new URL(`${API}/items`);
  if (q) url.searchParams.set('q', q);
  if (barcode) url.searchParams.set('barcode', barcode);
  const res = await fetch(url);
  const items = await res.json();
  if (items.length){
    const item = items[0];
    const idx = state.cart.findIndex(l => l.item_id === item.id);
    if (idx >= 0){ state.cart[idx].quantity += 1; }
    else { state.cart.push({ item_id: item.id, name: item.name, quantity: 1 }); }
    $('barcode').value=''; $('query').value='';
    renderCart();
  } else {
    alert('No item found');
  }
};

$('checkoutBtn').onclick = async () => {
  if (!state.user) return alert('Login first');
  const payload = {
    cashier_id: state.user.id,
    lines: state.cart.map(l => ({ item_id: l.item_id, quantity: l.quantity })),
    override_negative_stock: $('overrideNeg').checked,
    manager_pin: $('managerPin').value.trim() || null,
  };
  const res = await fetch(`${API}/checkout`, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)});
  if (res.status === 201){
    const sale = await res.json();
    alert(`Sale completed. Total: ${fmt(sale.total)}`);
    state.cart = []; renderCart(); loadLowStock();
  } else if (res.status === 409){
    alert('Insufficient stock; manager override required');
  } else {
    alert('Checkout failed');
  }
};

async function loadLowStock(){
  const res = await fetch(`${API}/reports/low-stock`);
  const data = await res.json();
  const ul = $('lowStock'); ul.innerHTML = '';
  for (const it of data){
    const li = document.createElement('li');
    li.textContent = `${it.name} — stock ${it.current_stock}/${it.reorder_point}`;
    ul.appendChild(li);
  }
}

function renderCart(){
  let total = 0;
  const tbody = $('cartBody');
  tbody.innerHTML = '';
  for (const l of state.cart){
    const tr = document.createElement('tr');
    tr.innerHTML = `<td>${l.name}</td><td>${l.quantity}</td><td>-</td><td>-</td>`;
    tbody.appendChild(tr);
  }
  $('total').textContent = `Total: ${fmt(total)}`;
}

// Focus barcode input by default
window.onload = () => $('barcode').focus();
