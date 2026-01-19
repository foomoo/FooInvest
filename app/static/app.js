/**
 * Investment Counselor Client-Side Logic
 * 
 * Handles UI interactions, API calls, and dynamic content rendering.
 */

console.log("Investment Counselor App Loaded");

// Event Listener for the "Run Full Analysis" button
document.getElementById('runAnalysisBtn').addEventListener('click', async () => {
    const btn = document.getElementById('runAnalysisBtn');
    
    // Disable button to prevent multiple clicks
    btn.disabled = true;
    btn.innerText = "Running Analysis...";

    // Update the visual status of all 5 steps to "In Progress"
    for (let i = 1; i <= 5; i++) {
        const badge = document.getElementById(`status-${i}`);
        badge.className = "badge bg-warning rounded-pill";
        badge.innerText = "In Progress";
    }

    try {
        // Trigger the backend analysis pipeline
        const response = await fetch('/api/run-analysis', { method: 'POST' });
        
        if (response.ok) {
            // If successful, mark all steps as "Completed"
            for (let i = 1; i <= 5; i++) {
                const badge = document.getElementById(`status-${i}`);
                badge.className = "badge bg-success rounded-pill";
                badge.innerText = "Completed";
            }
            
            // Fetch and display the generated results
            loadResults();
            loadInstitutions();
        } else {
            alert("Analysis failed!");
        }
    } catch (error) {
        console.error("Error:", error);
        alert("An error occurred.");
    } finally {
        // Re-enable the button
        btn.disabled = false;
        btn.innerText = "Run Full Analysis";
    }
});

/**
 * Fetches the top 20 investment results from the API and renders the table.
 */
async function loadResults() {
    const response = await fetch('/api/results');
    const data = await response.json();
    
    const tbody = document.getElementById('results-table-body');
    tbody.innerHTML = '';
    
    // Create table rows for each enterprise
    data.forEach(ent => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${ent.name}</td>
            <td>${ent.ticker}</td>
            <td>${ent.sector}</td>
            <td>${ent.total_score.toFixed(2)}</td>
            <td>${ent.recommendation}</td>
            <td>${ent.target_position_range}</td>
        `;
        tbody.appendChild(tr);
    });
    
    // Show the results section
    document.getElementById('results-section').style.display = 'block';
}

/**
 * Fetches the selected institutions from the API and renders the table.
 */
async function loadInstitutions() {
    const response = await fetch('/api/institutions');
    const data = await response.json();
    
    const tbody = document.getElementById('institutions-table-body');
    tbody.innerHTML = '';
    
    // Create table rows for each institution
    data.forEach(inst => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${inst.name}</td>
            <td>${inst.type}</td>
            <td>${inst.geography}</td>
            <td>${inst.score}</td>
        `;
        tbody.appendChild(tr);
    });
    
    // Show the institutions section
    document.getElementById('institutions-section').style.display = 'block';
}
