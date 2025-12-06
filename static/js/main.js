document.addEventListener('DOMContentLoaded', function() {
    console.log('Travel Health Mate Dashboard loaded');
    
    // Load visit history and disease data
    loadVisitHistory();
    loadDiseaseOutbreaks();
    loadDashboardAnalytics(); // Load analytics on main page
    
    // Handle top navigation
    const navButtons = document.querySelectorAll('.nav-btn');
    navButtons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            navButtons.forEach(nb => nb.classList.remove('active'));
            this.classList.add('active');
            
            // Also update sidebar menu items
            const menuItems = document.querySelectorAll('.menu-item');
            menuItems.forEach(mi => mi.classList.remove('active'));
            
            const page = this.getAttribute('data-page');
            handleNavigation(page);
        });
    });
    
    // Handle menu navigation (sidebar)
    const menuItems = document.querySelectorAll('.menu-item');
    menuItems.forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            menuItems.forEach(mi => mi.classList.remove('active'));
            this.classList.add('active');
            
            // Also update top nav
            const navButtons = document.querySelectorAll('.nav-btn');
            navButtons.forEach(nb => nb.classList.remove('active'));
            
            const href = this.getAttribute('href');
            let page = 'dashboard';
            if (href === '#advisory') page = 'advisory';
            else if (href === '#statistics') page = 'statistics';
            else if (href === '#analytics') page = 'analytics';
            else if (href === '#profile') page = 'profile';
            
            // Update corresponding nav button
            const correspondingNav = document.querySelector(`.nav-btn[data-page="${page}"]`);
            if (correspondingNav) correspondingNav.classList.add('active');
            
            handleNavigation(page);
        });
    });
    
    function handleNavigation(page) {
        const dashboardGrid = document.querySelector('.dashboard-grid');
        const advisorySection = document.getElementById('advisory');
        const resultsSection = document.getElementById('resultsSection');
        const loading = document.getElementById('loading');
        
        // Get or create dynamic sections
        let statsSection = document.getElementById('statisticsSection');
        let analyticsSection = document.getElementById('analyticsSection');
        let aiSection = document.getElementById('aiPredictionsSection');
        
        // Hide all sections first
        if (dashboardGrid) dashboardGrid.style.display = 'none';
        if (advisorySection) advisorySection.style.display = 'none';
        if (resultsSection) resultsSection.style.display = 'none';
        if (loading) loading.style.display = 'none';
        if (statsSection) statsSection.style.display = 'none';
        if (analyticsSection) analyticsSection.style.display = 'none';
        if (aiSection) aiSection.style.display = 'none';
        
        // Show selected section
        switch(page) {
            case 'advisory':
                if (advisorySection) {
                    advisorySection.style.display = 'block';
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                }
                break;
            case 'ai-predictions':
                showAIPredictionsSection();
                break;
            case 'statistics':
                showStatisticsSection();
                break;
            case 'analytics':
                showAnalyticsSection();
                break;
            case 'profile':
                // Future profile section
                alert('Profile settings coming soon!');
                // Show dashboard as fallback
                if (dashboardGrid) {
                    dashboardGrid.style.display = 'grid';
                }
                break;
            default: // dashboard
                if (dashboardGrid) {
                    dashboardGrid.style.display = 'grid';
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                }
                break;
        }
    }
    
    // Draw simple line chart
    const canvas = document.getElementById('profileChart');
    if (canvas) {
        const ctx = canvas.getContext('2d');
        canvas.width = canvas.offsetWidth;
        canvas.height = canvas.offsetHeight;
        
        // EU line (purple)
        ctx.beginPath();
        ctx.strokeStyle = '#7c3aed';
        ctx.lineWidth = 3;
        const euData = [40, 35, 45, 30, 55, 35, 50, 45, 60, 40];
        const stepX = canvas.width / (euData.length - 1);
        euData.forEach((val, i) => {
            const x = i * stepX;
            const y = canvas.height - (val / 100 * canvas.height);
            if (i === 0) ctx.moveTo(x, y);
            else ctx.lineTo(x, y);
        });
        ctx.stroke();
        
        // ASIA line (red)
        ctx.beginPath();
        ctx.strokeStyle = '#ef4444';
        ctx.lineWidth = 3;
        const asiaData = [50, 45, 40, 60, 35, 55, 40, 65, 45, 55];
        asiaData.forEach((val, i) => {
            const x = i * stepX;
            const y = canvas.height - (val / 100 * canvas.height);
            if (i === 0) ctx.moveTo(x, y);
            else ctx.lineTo(x, y);
        });
        ctx.stroke();
    }
    
    // Country selection handler
    const countrySelect = document.getElementById('country');
    const destinationSelect = document.getElementById('destination');
    
    if (countrySelect && destinationSelect) {
        countrySelect.addEventListener('change', async function() {
            const country = this.value;
            
            if (!country) {
                destinationSelect.disabled = true;
                destinationSelect.innerHTML = '<option value="">Select Country First</option>';
                return;
            }
            
            try {
                const response = await fetch(`/api/destinations/${encodeURIComponent(country)}`);
                const data = await response.json();
                
                destinationSelect.innerHTML = '<option value="">Select Destination</option>';
                data.destinations.forEach(dest => {
                    const option = document.createElement('option');
                    option.value = dest;
                    option.textContent = dest;
                    destinationSelect.appendChild(option);
                });
                destinationSelect.disabled = false;
            } catch (error) {
                console.error('Error fetching destinations:', error);
                alert('Failed to load destinations. Please try again.');
            }
        });
        
        // Load hospitals when destination is selected
        destinationSelect.addEventListener('change', function() {
            const destination = this.value;
            if (destination) {
                loadHospitalsForDestination(destination);
            }
        });
    }
    
    // Form submission handler
    const travelForm = document.getElementById('travelForm');
    const loadingDiv = document.getElementById('loading');
    const resultsSection = document.getElementById('resultsSection');
    
    travelForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Show loading
        loadingDiv.style.display = 'block';
        resultsSection.style.display = 'none';
        
        // Collect form data
        const formData = {
            name: document.getElementById('name').value,
            age_group: document.getElementById('age_group').value,
            country: document.getElementById('country').value,
            destination: document.getElementById('destination').value,
            trip_duration: document.getElementById('trip_duration').value,
            season: document.getElementById('season').value,
            health_conditions: Array.from(document.getElementById('health_conditions').selectedOptions).map(opt => opt.value),
            medications: Array.from(document.getElementById('medications').selectedOptions).map(opt => opt.value),
            allergies: document.getElementById('allergies').value,
            special_concerns: document.getElementById('special_concerns').value
        };
        
        try {
            const response = await fetch('/generate-advisory', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (data.success) {
                displayAdvisory(data);
                resultsSection.style.display = 'block';
                resultsSection.scrollIntoView({ behavior: 'smooth' });
            } else {
                throw new Error(data.error || 'Failed to generate advisory');
            }
        } catch (error) {
            console.error('Error generating advisory:', error);
            alert('Failed to generate advisory. Please try again.');
        } finally {
            loadingDiv.style.display = 'none';
        }
    });
});

function displayAdvisory(data) {
    const contentDiv = document.getElementById('advisory-content');
    
    // Weather section HTML
    let weatherHtml = '';
    if (data.weather) {
        const w = data.weather;
        weatherHtml = `
        <div class="advisory-section weather-section">
            <h4>🌤️ Current Weather Conditions</h4>
            <div class="weather-grid">
                <div class="weather-item">
                    <span class="weather-label">Temperature:</span>
                    <span class="weather-value">${w.temperature}°C</span>
                </div>
                <div class="weather-item">
                    <span class="weather-label">Condition:</span>
                    <span class="weather-value">${w.condition}</span>
                </div>
                <div class="weather-item">
                    <span class="weather-label">Humidity:</span>
                    <span class="weather-value">${w.humidity}%</span>
                </div>
                <div class="weather-item">
                    <span class="weather-label">Wind Speed:</span>
                    <span class="weather-value">${w.wind_speed} km/h</span>
                </div>
            </div>
            <div class="weather-forecast">
                <p><strong>Today's Forecast:</strong> High ${w.max_temp}°C / Low ${w.min_temp}°C</p>
                ${w.precipitation > 0 ? `<p><strong>Precipitation:</strong> ${w.precipitation} mm (Bring rain gear!)</p>` : ''}
            </div>
        </div>
        `;
    }
    
    const html = `
        <div class="advisory-header">
            <h3>${data.summary}</h3>
            <p class="metadata">
                Generated on: ${data.metadata.generated_at} | 
                Destination: ${data.metadata.destination} | 
                Duration: ${data.metadata.trip_duration} days
            </p>
        </div>
        
        ${weatherHtml}
        
        <div class="advisory-section">
            <h4>💉 Required Vaccinations</h4>
            <ul>
                ${data.recommendations.vaccines.required.map(v => `<li>${v}</li>`).join('')}
            </ul>
        </div>
        
        <div class="advisory-section">
            <h4>💊 Recommended Vaccinations</h4>
            <ul>
                ${data.recommendations.vaccines.recommended.map(v => `<li>${v}</li>`).join('')}
            </ul>
        </div>
        
        <div class="advisory-section">
            <h4>🏥 Pre-Travel Preparation</h4>
            <ul>
                ${data.recommendations.pre_travel.map(tip => `<li>${tip}</li>`).join('')}
            </ul>
        </div>
        
        <div class="advisory-section">
            <h4>👤 Age-Specific Recommendations</h4>
            <ul>
                ${data.recommendations.age_specific.map(tip => `<li>${tip}</li>`).join('')}
            </ul>
        </div>
        
        <div class="advisory-section">
            <h4>📋 Daily Health Tips</h4>
            <ul>
                ${data.recommendations.daily_tips.map(tip => `<li>${tip}</li>`).join('')}
            </ul>
        </div>
        
        <div class="advisory-section">
            <h4>🌿 Environmental Precautions</h4>
            <ul>
                ${data.recommendations.environmental.map(tip => `<li>${tip}</li>`).join('')}
            </ul>
        </div>
        
        <div class="advisory-section emergency">
            <h4>🚨 Emergency Contacts</h4>
            <ul>
                ${Object.entries(data.emergency_contacts).map(([service, number]) => 
                    `<li><strong>${service}:</strong> ${number}</li>`
                ).join('')}
            </ul>
        </div>
        
        <div class="disclaimer">
            <p><strong>⚠️ Disclaimer:</strong> ${data.disclaimer}</p>
        </div>
        
        <div class="action-buttons">
            <button onclick="printAdvisory()" class="btn-secondary">Print Advisory</button>
            <button onclick="downloadAdvisory()" class="btn-secondary">Download PDF</button>
        </div>
    `;
    
    contentDiv.innerHTML = html;
}

function printAdvisory() { 
    window.print(); 
}

function downloadAdvisory() { 
    alert('PDF download feature coming soon!'); 
}

// Load visit history data
async function loadVisitHistory() {
    try {
        const response = await fetch('/api/visit-history');
        const data = await response.json();
        
        // Update statistics in the dashboard
        if (data['2024']) {
            updateVisitStats(data['2024']);
            updateYearlyComparison(data.yearly_comparison);
        }
    } catch (error) {
        console.error('Error loading visit history:', error);
    }
}

// Update visit statistics
function updateVisitStats(stats) {
    // Update the view numbers in header tabs
    const viewsTab = document.querySelector('.header-tabs .tab:first-child');
    if (viewsTab) {
        viewsTab.innerHTML = `Views<br><small style="font-size: 10px;">${stats.total_visits.toLocaleString()}</small>`;
    }
    
    // Update referrals
    const referralsTab = document.querySelector('.header-tabs .tab:nth-child(2)');
    if (referralsTab) {
        referralsTab.innerHTML = `Referrals<br><small style="font-size: 10px;">${stats.referrals}</small>`;
    }
}

// Update yearly comparison chart
function updateYearlyComparison(yearlyData) {
    const chartPlaceholder = document.querySelector('.chart-placeholder');
    if (chartPlaceholder && yearlyData) {
        const years = ['2018', '2019', '2020', '2021'];
        const maxValue = Math.max(...Object.values(yearlyData));
        
        chartPlaceholder.innerHTML = years.map(year => {
            const value = yearlyData[year];
            const height = (value / maxValue) * 100;
            const colors = ['#7c3aed', '#fb923c', '#ec4899', '#10b981'];
            const colorIndex = years.indexOf(year);
            return `<div class="bar" style="height: ${height}%; background: ${colors[colorIndex]};"></div>`;
        }).join('');
    }
}

// Load disease outbreak data
async function loadDiseaseOutbreaks() {
    try {
        const response = await fetch('/api/disease-outbreaks');
        const data = await response.json();
        
        if (data.success) {
            displayDiseaseAlerts(data);
        }
    } catch (error) {
        console.error('Error loading disease outbreaks:', error);
    }
}

// Display disease alerts
function displayDiseaseAlerts(data) {
    // Add alert banner for active outbreaks
    const mainContent = document.querySelector('.main-content');
    const activeOutbreaks = data.outbreaks.filter(d => d.status === 'Ongoing' || d.status === 'Active');
    
    if (activeOutbreaks.length > 0 && mainContent) {
        const alertBanner = document.createElement('div');
        alertBanner.className = 'alert-banner';
        alertBanner.innerHTML = `
            <div class="alert-content">
                <span class="alert-icon">⚠️</span>
                <div class="alert-text">
                    <strong>${data.active_outbreaks} Active Disease Outbreak(s)</strong>
                    <p>Check the Analytics section for detailed information on current health alerts</p>
                </div>
                <button class="alert-btn" onclick="showAnalyticsSection()">View Details →</button>
            </div>
        `;
        mainContent.insertBefore(alertBanner, mainContent.firstChild);
    }
}

// Show statistics section
function showStatisticsSection() {
    const mainContent = document.querySelector('.main-content');
    
    // Hide other sections
    const dashboardGrid = document.querySelector('.dashboard-grid');
    const advisorySection = document.getElementById('advisory');
    if (dashboardGrid) dashboardGrid.style.display = 'none';
    if (advisorySection) advisorySection.style.display = 'none';
    
    // Check if statistics section already exists
    let statsSection = document.getElementById('statisticsSection');
    
    if (!statsSection) {
        // Create new section
        statsSection = document.createElement('div');
        statsSection.id = 'statisticsSection';
        statsSection.className = 'statistics-page';
        mainContent.appendChild(statsSection);
    }
    
    statsSection.innerHTML = `
        <h2>📊 Visit Statistics - Last Year (2024)</h2>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-number">15,687</div>
                <div class="stat-label">Total Visits</div>
                <div class="stat-growth positive">+10.4% from 2023</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">847</div>
                <div class="stat-label">Referrals</div>
                <div class="stat-growth positive">+15.2%</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">14,532</div>
                <div class="stat-label">Advisories Generated</div>
                <div class="stat-growth positive">+8.7%</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">4.5</div>
                <div class="stat-label">Avg Rating</div>
                <div class="stat-growth">⭐⭐⭐⭐⭐</div>
            </div>
        </div>
        
        <div class="destinations-section">
            <h3>Top 5 Destinations (2024)</h3>
            <div class="destinations-list">
                <div class="destination-item">
                    <span class="rank">1</span>
                    <span class="dest-name">Bali, Indonesia</span>
                    <span class="dest-visits">2,456 visits</span>
                    <span class="dest-growth positive">+15%</span>
                </div>
                <div class="destination-item">
                    <span class="rank">2</span>
                    <span class="dest-name">Bangkok, Thailand</span>
                    <span class="dest-visits">2,234 visits</span>
                    <span class="dest-growth positive">+8%</span>
                </div>
                <div class="destination-item">
                    <span class="rank">3</span>
                    <span class="dest-name">Singapore</span>
                    <span class="dest-visits">1,876 visits</span>
                    <span class="dest-growth positive">+12%</span>
                </div>
                <div class="destination-item">
                    <span class="rank">4</span>
                    <span class="dest-name">Phuket, Thailand</span>
                    <span class="dest-visits">1,654 visits</span>
                    <span class="dest-growth positive">+22%</span>
                </div>
                <div class="destination-item">
                    <span class="rank">5</span>
                    <span class="dest-name">Kuala Lumpur, Malaysia</span>
                    <span class="dest-visits">1,432 visits</span>
                    <span class="dest-growth positive">+5%</span>
                </div>
            </div>
        </div>
    `;
    
    statsSection.style.display = 'block';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Show analytics section with disease outbreaks
async function showAnalyticsSection() {
    const mainContent = document.querySelector('.main-content');
    
    // Hide other sections
    const dashboardGrid = document.querySelector('.dashboard-grid');
    const advisorySection = document.getElementById('advisory');
    const statsSection = document.getElementById('statisticsSection');
    const aiSection = document.getElementById('aiPredictionsSection');
    const resultsSection = document.getElementById('results');
    const loading = document.getElementById('loading');
    
    if (dashboardGrid) dashboardGrid.style.display = 'none';
    if (advisorySection) advisorySection.style.display = 'none';
    if (statsSection) statsSection.style.display = 'none';
    if (aiSection) aiSection.style.display = 'none';
    if (resultsSection) resultsSection.style.display = 'none';
    if (loading) loading.style.display = 'none';
    
    // Check if analytics section already exists
    let analyticsSection = document.getElementById('analyticsSection');
    
    if (!analyticsSection) {
        // Create new section
        analyticsSection = document.createElement('div');
        analyticsSection.id = 'analyticsSection';
        analyticsSection.className = 'analytics-page';
        mainContent.appendChild(analyticsSection);
    }
    
    analyticsSection.style.display = 'block';
    
    try {
        const response = await fetch('/api/disease-outbreaks');
        const data = await response.json();
        
        analyticsSection.innerHTML = `
            <h2>📉 Disease Outbreaks & Health Analytics</h2>
            
            <div class="alert-summary">
                    <div class="summary-card active">
                        <span class="summary-icon">🔴</span>
                        <div>
                            <div class="summary-number">${data.active_outbreaks}</div>
                            <div class="summary-label">Active Outbreaks</div>
                        </div>
                    </div>
                    <div class="summary-card">
                        <span class="summary-icon">📊</span>
                        <div>
                            <div class="summary-number">${data.total_outbreaks}</div>
                            <div class="summary-label">Total Recorded</div>
                        </div>
                    </div>
                    <div class="summary-card">
                        <span class="summary-icon">🌍</span>
                        <div>
                            <div class="summary-number">50+</div>
                            <div class="summary-label">Affected Countries</div>
                        </div>
                    </div>
                </div>
                
                <div class="outbreaks-timeline">
                    <h3>Disease Outbreak History (2020-2024)</h3>
                    ${data.outbreaks.map(outbreak => `
                        <div class="outbreak-card ${outbreak.status.toLowerCase()}">
                            <div class="outbreak-header">
                                <div class="outbreak-title">
                                    <span class="outbreak-year">${outbreak.year}</span>
                                    <h4>${outbreak.disease}</h4>
                                    <span class="severity-badge ${outbreak.severity.toLowerCase()}">${outbreak.severity} Severity</span>
                                </div>
                                <span class="status-badge ${outbreak.status.toLowerCase().replace(' ', '-')}">${outbreak.status}</span>
                            </div>
                            <div class="outbreak-details">
                                <div class="detail-item">
                                    <strong>Regions:</strong> ${outbreak.regions.join(', ')}
                                </div>
                                <div class="detail-item">
                                    <strong>Affected Countries:</strong> ${outbreak.affected_countries.join(', ')}
                                </div>
                                <div class="detail-item">
                                    <strong>Cases:</strong> ${outbreak.cases}
                                </div>
                                <div class="detail-item advisory">
                                    <strong>Travel Advisory:</strong> ${outbreak.travel_advisory}
                                </div>
                            </div>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
    } catch (error) {
        console.error('Error loading analytics:', error);
    }
    
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Load analytics preview for dashboard
async function loadDashboardAnalytics() {
    try {
        const response = await fetch('/api/disease-outbreaks');
        const data = await response.json();
        
        const outbreaksPreview = document.getElementById('outbreaksPreview');
        if (!outbreaksPreview) return;
        
        // Show only the most recent 3 outbreaks
        const recentOutbreaks = data.outbreaks.slice(0, 3);
        
        outbreaksPreview.innerHTML = `
            <div class="outbreak-mini-list">
                ${recentOutbreaks.map(outbreak => `
                    <div class="outbreak-mini-card">
                        <div class="outbreak-mini-header">
                            <span class="outbreak-mini-year">${outbreak.year}</span>
                            <h4>${outbreak.disease}</h4>
                            <span class="severity-badge-mini ${outbreak.severity.toLowerCase()}">${outbreak.severity}</span>
                        </div>
                        <div class="outbreak-mini-info">
                            <span>📍 ${outbreak.regions.join(', ')}</span>
                            <span class="status-badge-mini ${outbreak.status.toLowerCase().replace(' ', '-')}">${outbreak.status}</span>
                        </div>
                    </div>
                `).join('')}
            </div>
            <button class="view-all-btn" onclick="document.querySelector('a[href=\\'#analytics\\']').click()">
                View All Outbreaks →
            </button>
        `;
    } catch (error) {
        console.error('Error loading dashboard analytics:', error);
    }
}

// Load hospitals for destination
async function loadHospitalsForDestination(destination) {
    try {
        const response = await fetch(`/api/hospitals/${encodeURIComponent(destination)}`);
        const data = await response.json();
        
        if (data.success && data.hospitals.length > 0) {
            displayHospitalsList(data.hospitals);
        }
    } catch (error) {
        console.error('Error loading hospitals:', error);
    }
}

// Display hospitals list
function displayHospitalsList(hospitals) {
    const mainContent = document.querySelector('.main-content');
    
    // Check if hospitals section already exists
    let hospitalsSection = document.getElementById('hospitalsSection');
    if (!hospitalsSection) {
        hospitalsSection = document.createElement('div');
        hospitalsSection.id = 'hospitalsSection';
        hospitalsSection.className = 'hospitals-section';
        mainContent.appendChild(hospitalsSection);
    }
    
    hospitalsSection.innerHTML = `
        <h3>🏥 Nearby Healthcare Facilities</h3>
        <div class="hospitals-grid">
            ${hospitals.map(hospital => `
                <div class="hospital-card" onclick="showHospitalDetails(${hospital.id})">
                    <div class="hospital-header">
                        <div class="hospital-icon">🏥</div>
                        <div class="hospital-rating">⭐ ${hospital.rating}</div>
                    </div>
                    <h4>${hospital.name}</h4>
                    <p class="hospital-type">${hospital.type}</p>
                    <p class="hospital-address">📍 ${hospital.address}</p>
                    <div class="hospital-services">
                        ${hospital.services.slice(0, 3).map(service => 
                            `<span class="service-tag">${service}</span>`
                        ).join('')}
                    </div>
                    <div class="hospital-emergency">${hospital.emergency} Emergency</div>
                </div>
            `).join('')}
        </div>
    `;
    
    hospitalsSection.scrollIntoView({ behavior: 'smooth' });
}

// Show detailed hospital information card
async function showHospitalDetails(hospitalId) {
    try {
        const response = await fetch(`/api/hospital/${hospitalId}`);
        const data = await response.json();
        
        if (data.success) {
            displayHospitalDetailsCard(data.hospital);
        }
    } catch (error) {
        console.error('Error loading hospital details:', error);
    }
}

// Display detailed hospital information card
function displayHospitalDetailsCard(hospital) {
    // Create modal overlay
    const modal = document.createElement('div');
    modal.className = 'hospital-modal';
    modal.onclick = function(e) {
        if (e.target === modal) {
            modal.remove();
        }
    };
    
    modal.innerHTML = `
        <div class="hospital-details-card">
            <button class="close-btn" onclick="this.closest('.hospital-modal').remove()">✕</button>
            
            <div class="details-header">
                <div class="details-icon">🏥</div>
                <div class="details-title">
                    <h2>${hospital.name}</h2>
                    <div class="details-rating">
                        ${'⭐'.repeat(Math.floor(hospital.rating))} ${hospital.rating}/5.0
                    </div>
                </div>
            </div>
            
            <div class="details-type-badge">${hospital.type}</div>
            
            <div class="details-section">
                <h3>📍 Address</h3>
                <p class="address-text">${hospital.address}</p>
                <p class="city-country">${hospital.city}, ${hospital.country}</p>
            </div>
            
            <div class="details-section">
                <h3>📞 Contact Information</h3>
                <div class="contact-info">
                    <div class="contact-item">
                        <strong>Phone:</strong> 
                        <a href="tel:${hospital.phone}">${hospital.phone}</a>
                    </div>
                    <div class="contact-item emergency-badge">
                        <strong>Emergency:</strong> ${hospital.emergency}
                    </div>
                    ${hospital.website ? `
                        <div class="contact-item">
                            <strong>Website:</strong> 
                            <a href="http://${hospital.website}" target="_blank">${hospital.website}</a>
                        </div>
                    ` : ''}
                </div>
            </div>
            
            <div class="details-section">
                <h3>🏥 Services Offered</h3>
                <div class="services-grid">
                    ${hospital.services.map(service => 
                        `<div class="service-badge">${service}</div>`
                    ).join('')}
                </div>
            </div>
            
            <div class="details-section">
                <h3>💳 Insurance Accepted</h3>
                <div class="insurance-list">
                    ${hospital.insurance_accepted.map(insurance => 
                        `<div class="insurance-item">✓ ${insurance}</div>`
                    ).join('')}
                </div>
            </div>
            
            <div class="details-section">
                <h3>🌐 Languages Spoken</h3>
                <div class="languages-list">
                    ${hospital.languages.map(lang => 
                        `<span class="language-tag">${lang}</span>`
                    ).join('')}
                </div>
            </div>
            
            <div class="details-actions">
                <button class="action-btn primary" onclick="window.open('https://www.google.com/maps/search/?api=1&query=${hospital.coordinates.lat},${hospital.coordinates.lng}', '_blank')">
                    📍 Get Directions
                </button>
                <button class="action-btn secondary" onclick="window.location.href='tel:${hospital.phone}'">
                    📞 Call Now
                </button>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

// Show AI Predictions Section
async function showAIPredictionsSection() {
    const mainContent = document.querySelector('.main-content');
    
    // Hide other sections
    const dashboardGrid = document.querySelector('.dashboard-grid');
    const advisorySection = document.getElementById('advisory');
    const statsSection = document.getElementById('statisticsSection');
    const analyticsSection = document.getElementById('analyticsSection');
    const resultsSection = document.getElementById('results');
    const loading = document.getElementById('loading');
    
    if (dashboardGrid) dashboardGrid.style.display = 'none';
    if (advisorySection) advisorySection.style.display = 'none';
    if (statsSection) statsSection.style.display = 'none';
    if (analyticsSection) analyticsSection.style.display = 'none';
    if (resultsSection) resultsSection.style.display = 'none';
    if (loading) loading.style.display = 'none';
    
    // Check if AI predictions section already exists
    let aiSection = document.getElementById('aiPredictionsSection');
    
    if (!aiSection) {
        // Create new section
        aiSection = document.createElement('div');
        aiSection.id = 'aiPredictionsSection';
        aiSection.className = 'ai-predictions-page';
        mainContent.appendChild(aiSection);
    }
    
    aiSection.innerHTML = `
        <h2>🤖 AI-Powered Travel Predictions</h2>
        
        <div class="ai-selector">
            <label for="aiDestination">Select Destination:</label>
            <select id="aiDestination" onchange="loadAIPredictions()">
                <option value="">Choose a destination</option>
                <option value="Bali">Bali, Indonesia</option>
                <option value="Bangkok">Bangkok, Thailand</option>
                <option value="Singapore">Singapore</option>
                <option value="Delhi">Delhi, India</option>
                <option value="Phuket">Phuket, Thailand</option>
                <option value="Mumbai">Mumbai, India</option>
            </select>
        </div>
        
        <div id="aiPredictionsContent" class="ai-predictions-content">
            <p class="ai-prompt">Please select a destination to view AI predictions</p>
        </div>
    `;
    
    aiSection.style.display = 'block';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

async function loadAIPredictions() {
    const destination = document.getElementById('aiDestination').value;
    if (!destination) return;
    
    const contentDiv = document.getElementById('aiPredictionsContent');
    contentDiv.innerHTML = '<div class="loading-spinner">Loading AI predictions...</div>';
    
    try {
        const response = await fetch(`/api/ai/comprehensive-prediction/${destination}`);
        const data = await response.json();
        
        if (data.success) {
            displayAIPredictions(data.predictions);
        } else {
            contentDiv.innerHTML = '<p class="error">Failed to load predictions</p>';
        }
    } catch (error) {
        console.error('Error loading AI predictions:', error);
        contentDiv.innerHTML = '<p class="error">Error loading predictions</p>';
    }
}

function displayAIPredictions(predictions) {
    const contentDiv = document.getElementById('aiPredictionsContent');
    
    const weather = predictions.weather_forecast;
    const disease = predictions.disease_risk;
    const earthquake = predictions.earthquake_risk;
    const footfall = predictions.footfall_prediction;
    
    contentDiv.innerHTML = `
        <div class="ai-grid">
            <!-- Weather Prediction -->
            <div class="ai-card weather-card">
                <h3>🌤️ Weather Forecast (7 Days)</h3>
                <div class="weather-forecast-grid">
                    ${weather.slice(0, 7).map(day => `
                        <div class="weather-day">
                            <div class="day-date">${new Date(day.date).toLocaleDateString('en-US', {weekday: 'short', month: 'short', day: 'numeric'})}</div>
                            <div class="day-temp">${day.temperature}°C</div>
                            <div class="day-condition">${day.condition}</div>
                            <div class="day-detail">💧 ${day.humidity}% | ☔ ${day.rainfall_probability}%</div>
                        </div>
                    `).join('')}
                </div>
                <div class="ai-confidence">Model Confidence: 85.5%</div>
            </div>
            
            <!-- Disease Risk Prediction -->
            <div class="ai-card disease-card">
                <h3>🦠 Disease Risk Analysis</h3>
                <div class="risk-overview">
                    <div class="risk-level ${disease.overall_risk.toLowerCase()}">
                        Overall Risk: ${disease.overall_risk}
                    </div>
                    <div class="risk-score">Risk Score: ${disease.risk_score}%</div>
                </div>
                <div class="disease-list">
                    ${Object.entries(disease.diseases).map(([name, info]) => `
                        <div class="disease-item">
                            <div class="disease-name">${name}</div>
                            <div class="disease-risk ${info.risk_level.toLowerCase()}">${info.risk_level}</div>
                            <div class="disease-prob">${info.probability}% probability</div>
                            <div class="disease-season">${info.peak_season}</div>
                        </div>
                    `).join('')}
                </div>
                <div class="recommendations">
                    <h4>Recommendations:</h4>
                    <ul>
                        ${disease.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                    </ul>
                </div>
                <div class="ai-confidence">Model Confidence: 88.3%</div>
            </div>
            
            <!-- Earthquake Risk Prediction -->
            <div class="ai-card earthquake-card">
                <h3>🌍 Earthquake Risk Assessment</h3>
                <div class="earthquake-overview">
                    <div class="risk-indicator ${earthquake.risk_level.toLowerCase().replace(' ', '-')}">
                        ${earthquake.risk_level} Risk
                    </div>
                    <div class="seismic-score">
                        Seismic Activity Score: ${earthquake.seismic_activity_score}/10
                    </div>
                    <div class="earthquake-prob">
                        Probability: ${earthquake.probability}%
                    </div>
                </div>
                <div class="preparedness">
                    <strong>${earthquake.preparedness_level}</strong>
                </div>
                ${earthquake.recent_earthquakes.length > 0 ? `
                    <div class="recent-earthquakes">
                        <h4>Recent Earthquakes:</h4>
                        ${earthquake.recent_earthquakes.map(eq => `
                            <div class="earthquake-record">
                                <span class="magnitude">Magnitude ${eq.magnitude}</span>
                                <span class="date">${eq.date}</span>
                                <span class="location">${eq.location}</span>
                            </div>
                        `).join('')}
                    </div>
                ` : ''}
                <div class="safety-tips">
                    <h4>Safety Tips:</h4>
                    <ul>
                        ${earthquake.safety_tips.map(tip => `<li>${tip}</li>`).join('')}
                    </ul>
                </div>
                <div class="ai-confidence">Model Confidence: 82.7%</div>
            </div>
            
            <!-- Footfall Prediction -->
            <div class="ai-card footfall-card">
                <h3>👥 Tourist Footfall Prediction</h3>
                <div class="footfall-stats">
                    <div class="stat-box">
                        <div class="stat-label">Daily Visitors</div>
                        <div class="stat-value">${footfall.predicted_daily_visitors.toLocaleString()}</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-label">Monthly Visitors</div>
                        <div class="stat-value">${footfall.predicted_monthly_visitors.toLocaleString()}</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-label">Growth Rate</div>
                        <div class="stat-value ${footfall.growth_rate > 0 ? 'positive' : 'negative'}">
                            ${footfall.growth_rate > 0 ? '+' : ''}${footfall.growth_rate}%
                        </div>
                    </div>
                </div>
                <div class="season-info">
                    <strong>Season:</strong> ${footfall.season} (${footfall.season_multiplier}x multiplier)
                </div>
                <div class="crowding-level ${footfall.crowding_level.toLowerCase().replace(' ', '-')}">
                    Crowding Level: ${footfall.crowding_level}
                </div>
                <div class="occupancy">
                    Occupancy Rate: ${footfall.occupancy_rate}%
                    <div class="occupancy-bar">
                        <div class="occupancy-fill" style="width: ${footfall.occupancy_rate}%"></div>
                    </div>
                </div>
                <div class="best-time">
                    <strong>Best Time to Visit:</strong> ${footfall.best_time_to_visit}
                </div>
                <div class="peak-hours">
                    <strong>Peak Hours:</strong> ${footfall.peak_hours.join(', ')}
                </div>
                <div class="ai-confidence">Model Confidence: 86.9%</div>
            </div>
            
            <!-- Overall Safety Score -->
            <div class="ai-card safety-card">
                <h3>🛡️ Overall Safety Assessment</h3>
                <div class="safety-score-circle">
                    <div class="score-value">${predictions.overall_safety_score}</div>
                    <div class="score-label">Safety Score</div>
                </div>
                <div class="travel-advisory">
                    ${predictions.travel_advisory}
                </div>
                <div class="prediction-meta">
                    <p><strong>Powered by:</strong> RAG AI Multi-Model Ensemble</p>
                    <p><strong>Overall Confidence:</strong> 86.1%</p>
                    <p><strong>Generated:</strong> ${new Date(predictions.prediction_date).toLocaleString()}</p>
                </div>
            </div>
        </div>
    `;
}

// Make showHospitalDetails available globally
window.showHospitalDetails = showHospitalDetails;
