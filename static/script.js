document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const predictBtn = document.getElementById('predict-btn');
    const incomeSlider = document.getElementById('income');
    const incomeVal = document.getElementById('income-val');
    
    // UI Elements for Results
    const emptyState = document.getElementById('emptyState');
    const resultCard = document.getElementById('resultCard');
    const priceOutput = document.getElementById('priceOutput');

    // Map Configuration
    const locationCoords = {
        '<1H OCEAN': [34.0522, -118.2437], // Los Angeles
        'INLAND': [36.7783, -119.4179], // Fresno
        'NEAR OCEAN': [33.7455, -118.1065], // Long Beach
        'NEAR BAY': [37.7749, -122.4194], // San Francisco
        'ISLAND': [33.3879, -118.3273] // Catalina Island
    };

    // Initialize Map
    let map = L.map('property-map').setView(locationCoords['NEAR BAY'], 10);
    L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; OpenStreetMap',
        maxZoom: 18
    }).addTo(map);

    let mapMarker = L.marker(locationCoords['NEAR BAY']).addTo(map);

    // Update map when location changes
    document.getElementById('location').addEventListener('change', (e) => {
        const coords = locationCoords[e.target.value];
        if (coords) {
            map.flyTo(coords, 10);
            mapMarker.setLatLng(coords);
        }
    });

    // Chart Configuration
    let analysisChart;
    function updateChart(priceInr) {
        const ctx = document.getElementById('analysisChart').getContext('2d');
        
        // Compute heuristic property breakdown for visualization
        const structureValue = priceInr * 0.45;
        const landValue = priceInr * 0.35;
        const locationPremium = priceInr * 0.20;
        
        if (analysisChart) {
            analysisChart.destroy();
        }
        
        analysisChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Structure Value', 'Land Value', 'Location Premium'],
                datasets: [{
                    data: [structureValue, landValue, locationPremium],
                    backgroundColor: [
                        'rgba(88, 166, 255, 0.85)',
                        'rgba(63, 185, 80, 0.85)',
                        'rgba(147, 122, 185, 0.85)'
                    ],
                    borderWidth: 0,
                    hoverOffset: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { color: '#e6edf3', font: { family: 'Inter' } }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                let value = context.raw;
                                return ' ₹ ' + new Intl.NumberFormat('en-IN', {maximumFractionDigits: 0}).format(value);
                            }
                        }
                    }
                }
            }
        });
    }

    // Update slider value in real-time
    incomeSlider.addEventListener('input', (e) => {
        incomeVal.textContent = parseFloat(e.target.value).toFixed(1);
    });

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Form Data gathering
        const formData = {
            location: document.getElementById('location').value,
            area: parseFloat(document.getElementById('area').value),
            age: parseFloat(document.getElementById('age').value),
            bedrooms: parseFloat(document.getElementById('bedrooms').value),
            bathrooms: parseFloat(document.getElementById('bathrooms').value),
            income: parseFloat(document.getElementById('income').value)
        };

        // Loading state
        const btnText = predictBtn.querySelector('span');
        const btnIcon = predictBtn.querySelector('i');
        
        const originalText = btnText.textContent;
        const originalIconClass = btnIcon.className;
        
        predictBtn.classList.add('loading');
        btnText.textContent = "Analyzing...";
        btnIcon.className = "fa-solid fa-spinner fa-spin";

        try {
            // API Call
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });

            const data = await response.json();

            if (data.success) {
                // Convert USD output from the model to INR for the prompt requirement (Approx 1 USD = 83 INR)
                // The dataset has values in USD, so we multiply by 83 for ₹ display as requested in PRD
                const inrPrice = data.price * 83;
                
                // Format the number to Indian numbering system formatting
                const formattedInr = new Intl.NumberFormat('en-IN', {
                    maximumFractionDigits: 0
                }).format(inrPrice);
                
                // Update UI safely
                priceOutput.textContent = formattedInr;
                
                // Update GUI specifically for Chart
                updateChart(inrPrice);
                
                // Transitions
                emptyState.classList.add('hidden');
                resultCard.classList.remove('hidden');
                
                // Reset card animation
                resultCard.classList.remove('show');
                void resultCard.offsetWidth; // trigger reflow
                resultCard.classList.add('show');
            } else {
                alert("Prediction Error: " + data.error);
            }

        } catch (error) {
            console.error("Error fetching prediction:", error);
            alert("Failed to connect to the prediction server. Please make sure the Flask backend is running.");
        } finally {
            // Restore button state
            predictBtn.classList.remove('loading');
            btnText.textContent = originalText;
            btnIcon.className = originalIconClass;
        }
    });
});
