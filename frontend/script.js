function createUser() {
  fetch('/api/create', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name: 'Vipin', email: 'vipin@example.com' })
  })
  .then(res => res.json())
  .then(data => console.log(data));
}

function updateUser() {
  fetch('/api/update/1', {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name: 'Updated Vipin', email: 'vipin@newmail.com' })
  })
  .then(res => res.json())
  .then(data => console.log(data));
}


function readUsers() {
  fetch('/api/read')
    .then(res => res.json())
    .then(data => console.log(data));
}


function deleteUser() {
  fetch('/api/delete/1', { method: 'DELETE' })
    .then(res => res.json())
    .then(data => console.log(data));
}

