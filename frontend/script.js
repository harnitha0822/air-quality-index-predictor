// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// Check API health on page load
window.addEventListener('DOMContentLoaded', () => {
    checkAPIHealth();
    setupFormSubmission();
});

// Check API Health
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const data = await response.json();
        
        const statusElement = document.getElementById('apiStatus');
        const modelsElement = document.getElementById('modelsLoaded');
        
        if (response.ok) {
            statusElement.textContent = '✅ Online';
            statusElement.classList.add('online');
            modelsElement.textContent = `${data.models_loaded} models`;
        } else {
            throw new Error('API not healthy');
        }
    } catch (error) {
        const statusElement = document.getElementById('apiStatus');
        statusElement.textContent = '❌ Offline';
        statusElement.classList.add('offline');
        document.getElementById('modelsLoaded').textContent = 'N/A';
        
        showError('Cannot connect to API. Please ensure the backend is running on http://localhost:8000');
    }
}

// Setup Form Submission
function setupFormSubmission() {
    const form = document.getElementById('predictionForm');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        await predictAQI();
    });
}

// Predict AQI
async function predictAQI() {
    // Hide previous results/errors
    document.getElementById('resultSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';

    // Get form data
    const formData = {
        PM2_5: parseFloat(document.getElementById('pm25').value),
        PM10: parseFloat(document.getElementById('pm10').value),
        NO: parseFloat(document.getElementById('no').value),
        NO2: parseFloat(document.getElementById('no2').value),
        NOx: parseFloat(document.getElementById('nox').value),
        NH3: parseFloat(document.getElementById('nh3').value),
        CO: parseFloat(document.getElementById('co').value),
        SO2: parseFloat(document.getElementById('so2').value),
        O3: parseFloat(document.getElementById('o3').value),
        Benzene: parseFloat(document.getElementById('benzene').value),
        Toluene: parseFloat(document.getElementById('toluene').value),
        Xylene: parseFloat(document.getElementById('xylene').value),
        model: document.getElementById('model').value
    };

    // Show loading state
    const submitButton = document.querySelector('button[type="submit"]');
    const originalText = submitButton.innerHTML;
    submitButton.innerHTML = '<span class="loading"></span> Predicting...';
    submitButton.disabled = true;

    try {
        const response = await fetch(`${API_BASE_URL}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        if (response.ok) {
            displayResult(data);
        } else {
            throw new Error(data.detail || 'Prediction failed');
        }
    } catch (error) {
        showError(error.message);
    } finally {
        submitButton.innerHTML = originalText;
        submitButton.disabled = false;
    }
}

// Display Result
function displayResult(data) {
    const resultSection = document.getElementById('resultSection');
    const aqiValue = document.getElementById('aqiValue');
    const aqiCategory = document.getElementById('aqiCategory');
    const modelUsed = document.getElementById('modelUsed');
    const predictionStatus = document.getElementById('predictionStatus');
    const healthAdvice = document.getElementById('healthAdvice');

    // Set AQI value
    const aqi = Math.round(data.aqi_prediction);
    aqiValue.textContent = aqi;

    // Get AQI category and color
    const categoryInfo = getAQICategory(aqi);
    aqiCategory.textContent = categoryInfo.category;
    
    // Update AQI display background
    const aqiDisplay = document.querySelector('.aqi-display');
    aqiDisplay.style.background = categoryInfo.gradient;

    // Set other details
    modelUsed.textContent = formatModelName(data.model_used);
    predictionStatus.textContent = data.status.toUpperCase();
    healthAdvice.textContent = categoryInfo.advice;

    // Show result with animation
    resultSection.style.display = 'block';
    resultSection.classList.add('fade-in');

    // Scroll to result
    resultSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Get AQI Category Information
function getAQICategory(aqi) {
    if (aqi <= 50) {
        return {
            category: 'Good',
            gradient: 'linear-gradient(135deg, #10b981 0%, #059669 100%)',
            advice: 'Air quality is satisfactory, and air pollution poses little or no risk.'
        };
    } else if (aqi <= 100) {
        return {
            category: 'Moderate',
            gradient: 'linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%)',
            advice: 'Air quality is acceptable. However, there may be a risk for some people, particularly those who are unusually sensitive to air pollution.'
        };
    } else if (aqi <= 150) {
        return {
            category: 'Unhealthy for Sensitive Groups',
            gradient: 'linear-gradient(135deg, #fb923c 0%, #f97316 100%)',
            advice: 'Members of sensitive groups may experience health effects. The general public is less likely to be affected.'
        };
    } else if (aqi <= 200) {
        return {
            category: 'Unhealthy',
            gradient: 'linear-gradient(135deg, #ef4444 0%, #dc2626 100%)',
            advice: 'Some members of the general public may experience health effects; members of sensitive groups may experience more serious health effects.'
        };
    } else if (aqi <= 300) {
        return {
            category: 'Very Unhealthy',
            gradient: 'linear-gradient(135deg, #a855f7 0%, #9333ea 100%)',
            advice: 'Health alert: The risk of health effects is increased for everyone.'
        };
    } else {
        return {
            category: 'Hazardous',
            gradient: 'linear-gradient(135deg, #7c2d12 0%, #431407 100%)',
            advice: 'Health warning of emergency conditions: everyone is more likely to be affected.'
        };
    }
}

// Format Model Name
function formatModelName(modelName) {
    return modelName
        .split('_')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
}

// Show Error
function showError(message) {
    const errorSection = document.getElementById('errorSection');
    const errorMessage = document.getElementById('errorMessage');
    
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    errorSection.classList.add('fade-in');
    
    // Scroll to error
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Fill Sample Data
function fillSampleData() {
    // Sample data for moderate air quality
    document.getElementById('pm25').value = 55.5;
    document.getElementById('pm10').value = 100.2;
    document.getElementById('no').value = 25.3;
    document.getElementById('no2').value = 40.1;
    document.getElementById('nox').value = 65.4;
    document.getElementById('nh3').value = 15.2;
    document.getElementById('co').value = 1.5;
    document.getElementById('so2').value = 10.3;
    document.getElementById('o3').value = 50.2;
    document.getElementById('benzene').value = 2.5;
    document.getElementById('toluene').value = 8.3;
    document.getElementById('xylene').value = 3.2;
    document.getElementById('model').value = 'random_forest';
}

// Clear Form
function clearForm() {
    document.getElementById('predictionForm').reset();
    document.getElementById('resultSection').style.display = 'none';
    document.getElementById('errorSection').style.display = 'none';
}

// Random Sample Data (for testing different scenarios)
function fillRandomSample() {
    const scenarios = [
        {
            name: 'Good Air Quality',
            data: {
                pm25: 12.0, pm10: 20.0, no: 5.0, no2: 10.0,
                nox: 15.0, nh3: 5.0, co: 0.3, so2: 2.0,
                o3: 30.0, benzene: 0.5, toluene: 2.0, xylene: 1.0
            }
        },
        {
            name: 'Moderate Air Quality',
            data: {
                pm25: 45.0, pm10: 85.0, no: 30.0, no2: 45.0,
                nox: 75.0, nh3: 25.0, co: 1.8, so2: 12.0,
                o3: 60.0, benzene: 3.0, toluene: 10.0, xylene: 4.0
            }
        },
        {
            name: 'Poor Air Quality',
            data: {
                pm25: 120.0, pm10: 200.0, no: 80.0, no2: 100.0,
                nox: 180.0, nh3: 60.0, co: 4.5, so2: 35.0,
                o3: 120.0, benzene: 8.0, toluene: 25.0, xylene: 10.0
            }
        }
    ];

    // Pick random scenario
    const scenario = scenarios[Math.floor(Math.random() * scenarios.length)];
    const data = scenario.data;

    document.getElementById('pm25').value = data.pm25;
    document.getElementById('pm10').value = data.pm10;
    document.getElementById('no').value = data.no;
    document.getElementById('no2').value = data.no2;
    document.getElementById('nox').value = data.nox;
    document.getElementById('nh3').value = data.nh3;
    document.getElementById('co').value = data.co;
    document.getElementById('so2').value = data.so2;
    document.getElementById('o3').value = data.o3;
    document.getElementById('benzene').value = data.benzene;
    document.getElementById('toluene').value = data.toluene;
    document.getElementById('xylene').value = data.xylene;

    console.log(`Filled with: ${scenario.name}`);
}
