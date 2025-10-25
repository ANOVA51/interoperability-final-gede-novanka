
const API_BASE = "http://127.0.0.1:8000";
const ADMIN_TOKEN = "admin"; 



async function fetchEvents() {
  const res = await fetch(`${API_BASE}/events`);
  const data = await res.json();

  const tbody = document.getElementById("eventTableBody");
  tbody.innerHTML = "";

  data.forEach(event => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${event.id}</td>
      <td><span class="view">${event.title}</span><input class="edit hidden" value="${event.title}"></td>
      <td><span class="view">${event.date}</span><input class="edit hidden" type="date" value="${event.date}"></td>
      <td><span class="view">${event.location}</span><input class="edit hidden" value="${event.location}"></td>
      <td><span class="view">${event.quota}</span><input class="edit hidden" type="number" value="${event.quota}"></td>
      <td>
        <button class="edit-btn" onclick="enableEdit(this, ${event.id})">Edit</button>
        <button class="delete-btn" onclick="deleteEvent(${event.id})">Hapus</button>
        <button class="save-btn hidden" onclick="saveEdit(this, ${event.id})">OK</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}


document.getElementById("eventForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const newEvent = {
    title: document.getElementById("title").value,
    date: document.getElementById("date").value,
    location: document.getElementById("location").value,
    quota: parseInt(document.getElementById("quota").value),
  };

  const res = await fetch(`${API_BASE}/events`, {
    method: "POST",
    headers: { 
      "Content-Type": "application/json",
      "Authorization": `Bearer ${ADMIN_TOKEN}`  
    },
    body: JSON.stringify(newEvent),
  });

  if (res.ok) {
    alert("Event berhasil ditambahkan!");
    fetchEvents();
    e.target.reset();
  } else {
    const err = await res.json();
    alert("Gagal menambahkan event: " + (err.detail || "Token invalid / tidak diizinkan."));
  }
});


async function deleteEvent(id) {
  if (!confirm("Yakin ingin menghapus event ini?")) return;

  const res = await fetch(`${API_BASE}/events/${id}`, { 
    method: "DELETE",
    headers: { "Authorization": `Bearer ${ADMIN_TOKEN}` }  
  });

  if (res.ok) {
    alert("Event berhasil dihapus!");
    fetchEvents();
  } else {
    const err = await res.json();
    alert("Gagal menghapus event: " + (err.detail || "Token invalid / tidak diizinkan."));
  }
}


function enableEdit(btn, id) {
  const row = btn.closest("tr");
  row.querySelectorAll(".view").forEach(el => el.classList.add("hidden"));
  row.querySelectorAll(".edit").forEach(el => el.classList.remove("hidden"));
  row.querySelector(".edit-btn").classList.add("hidden");
  row.querySelector(".delete-btn").classList.add("hidden");
  row.querySelector(".save-btn").classList.remove("hidden");
}


async function saveEdit(btn, id) {
  const row = btn.closest("tr");
  const inputs = row.querySelectorAll(".edit");

  const updatedEvent = {
    title: inputs[0].value,
    date: inputs[1].value,
    location: inputs[2].value,
    quota: parseInt(inputs[3].value),
  };

  const res = await fetch(`${API_BASE}/events/${id}`, {
    method: "PUT",
    headers: { 
      "Content-Type": "application/json",
      "Authorization": `Bearer ${ADMIN_TOKEN}`  
    },
    body: JSON.stringify(updatedEvent),
  });

  if (res.ok) {
    alert("Event berhasil diperbarui!");
    fetchEvents();
  } else {
    const err = await res.json();
    alert("Gagal memperbarui event: " + (err.detail || "Token invalid / tidak diizinkan."));
  }
}



async function fetchParticipants() {
  const res = await fetch(`${API_BASE}/participants`);
  const data = await res.json();

  const tbody = document.getElementById("participantTableBody");
  tbody.innerHTML = "";

  data.forEach(p => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${p.id}</td>
      <td>${p.name}</td>
      <td>${p.email}</td>
      <td>${p.event_id}</td>
    `;
    tbody.appendChild(tr);
  });
}


document.getElementById("participantForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const newParticipant = {
    name: document.getElementById("name").value,
    email: document.getElementById("email").value,
    event_id: parseInt(document.getElementById("event_id").value),
  };

  const res = await fetch(`${API_BASE}/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(newParticipant),
  });

  if (res.ok) {
    alert("Pendaftaran peserta berhasil!");
    fetchParticipants();
    e.target.reset();
  } else {
    const err = await res.json();
    alert("Gagal mendaftar: " + err.detail);
  }
});


fetchEvents();
fetchParticipants();
