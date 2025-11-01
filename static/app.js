async function loadDistricts() {
    const r = await fetch('/api/districts');
    const ds = await r.json();
    const sel = document.getElementById('districtSelect');
    sel.innerHTML = ds.map(d => `<option value="${d.id}">${d.name}</option>`).join('');
}

async function loadMetrics(id) {
    const r = await fetch(`/api/metrics/${id}?months=12`);
    const data = await r.json();

    document.getElementById('lastUpdated').textContent = 'Showing last 12 months';

    const latest = data[data.length - 1] || {};

    document.getElementById('metrics').innerHTML = `
        <div class="tile">
            <div>Jobs given (current month)</div>
            <div class="big">${latest.jobs_generated || 0}</div>
        </div>
        <div class="tile">
            <div>Money paid (Rs)</div>
            <div class="big">${latest.amount_spent || 0}</div>
        </div>
        <div class="tile">
            <div>Persons paid</div>
            <div class="big">${latest.persons_paid || 0}</div>
        </div>
        <div class="tile">
            <div>Mandays</div>
            <div class="big">${latest.mandays_generated || 0}</div>
        </div>
    `;
}

// Load metrics when "Load" button is clicked
document.getElementById('loadBtn').onclick = () => {
    const districtId = document.getElementById('districtSelect').value;
    loadMetrics(districtId);
};

// Detect user’s location and load district metrics automatically
document.getElementById('locBtn').onclick = () => {
    if (!navigator.geolocation) {
        alert('Geolocation not available');
        return;
    }

    navigator.geolocation.getCurrentPosition(
        async pos => {
            const r = await fetch(`/api/reverse?lat=${pos.coords.latitude}&lon=${pos.coords.longitude}`);
            const data = await r.json();

            if (data.district_id) {
                document.getElementById('districtSelect').value = data.district_id;
                loadMetrics(data.district_id);
            } else {
                alert('Could not auto-detect district; please pick manually');
            }
        },
        err => alert('Location denied')
    );
};

// Initial load of district list
loadDistricts();
