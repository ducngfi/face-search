// Face Matcher AI - Frontend JavaScript

const API_BASE = '';
let selectedFile = null;

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const uploadContent = document.getElementById('uploadContent');
const previewContainer = document.getElementById('previewContainer');
const previewImage = document.getElementById('previewImage');
const removeBtn = document.getElementById('removeBtn');
const searchBtn = document.getElementById('searchBtn');
const loadingState = document.getElementById('loadingState');
const resultsSection = document.getElementById('resultsSection');
const resultsGrid = document.getElementById('resultsGrid');
const resultsCount = document.getElementById('resultsCount');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const statusBadge = document.getElementById('statusBadge');
const statusText = document.getElementById('statusText');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    checkServerStatus();
    setupEventListeners();
});

// Check server and database status
async function checkServerStatus() {
    try {
        const response = await fetch(`${API_BASE}/api/status`);
        const data = await response.json();
        
        if (data.success) {
            statusText.textContent = `Database ready (${data.image_count} images)`;
            statusBadge.querySelector('.status-dot').style.background = 'var(--success)';
        } else {
            statusText.textContent = 'Database not found';
            statusBadge.querySelector('.status-dot').style.background = 'var(--error)';
        }
    } catch (error) {
        statusText.textContent = 'Server offline';
        statusBadge.querySelector('.status-dot').style.background = 'var(--error)';
    }
}

// Setup all event listeners
function setupEventListeners() {
    // Click to upload
    uploadArea.addEventListener('click', (e) => {
        if (e.target !== removeBtn && !removeBtn.contains(e.target)) {
            fileInput.click();
        }
    });
    
    // File input change
    fileInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            handleFileSelect(file);
        }
    });
    
    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });
    
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('dragover');
    });
    
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            handleFileSelect(file);
        }
    });
    
    // Remove button
    removeBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        resetUpload();
    });
    
    // Search button
    searchBtn.addEventListener('click', searchForMatches);
}

// Handle file selection
function handleFileSelect(file) {
    selectedFile = file;
    
    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImage.src = e.target.result;
        uploadContent.style.display = 'none';
        previewContainer.style.display = 'block';
        searchBtn.disabled = false;
    };
    reader.readAsDataURL(file);
    
    // Hide error if any
    hideError();
}

// Reset upload state
function resetUpload() {
    selectedFile = null;
    fileInput.value = '';
    uploadContent.style.display = 'block';
    previewContainer.style.display = 'none';
    searchBtn.disabled = true;
    hideError();
    hideResults();
}

// Search for matching faces
async function searchForMatches() {
    if (!selectedFile) return;
    
    // Show loading state
    showLoading();
    hideError();
    hideResults();
    
    try {
        const formData = new FormData();
        formData.append('image', selectedFile);
        
        const response = await fetch(`${API_BASE}/api/search`, {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        hideLoading();
        
        if (data.success) {
            displayResults(data.matches, data.total_found);
        } else {
            showError(data.error || 'An error occurred while searching');
        }
    } catch (error) {
        hideLoading();
        showError(`Network error: ${error.message}`);
    }
}

// Display search results
function displayResults(matches, totalFound) {
    resultsGrid.innerHTML = '';
    
    if (matches.length === 0) {
        showError('No matching faces found in the database. Try another image or adjust the search parameters.');
        return;
    }
    
    resultsCount.textContent = `${totalFound} match${totalFound !== 1 ? 'es' : ''} found`;
    resultsSection.style.display = 'block';
    
    matches.forEach((match, index) => {
        const card = createResultCard(match, index);
        resultsGrid.appendChild(card);
    });
    
    // Scroll to results
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 100);
}

// Create a result card
function createResultCard(match, index) {
    const card = document.createElement('div');
    card.className = 'result-card';
    card.style.animationDelay = `${index * 0.1}s`;
    
    const confidence = Math.round(match.confidence);
    
    card.innerHTML = `
        <img src="${match.image}" alt="${match.filename}" class="result-image">
        <div class="result-info">
            <div class="result-filename">${match.filename}</div>
            <div class="confidence-bar">
                <div class="confidence-label">
                    <span>Match Confidence</span>
                    <span class="confidence-value">${confidence}%</span>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${confidence}%"></div>
                </div>
            </div>
        </div>
    `;
    
    return card;
}

// Show loading state
function showLoading() {
    loadingState.style.display = 'block';
}

// Hide loading state
function hideLoading() {
    loadingState.style.display = 'none';
}

// Show error message
function showError(message) {
    errorText.textContent = message;
    errorMessage.style.display = 'flex';
}

// Hide error message
function hideError() {
    errorMessage.style.display = 'none';
}

// Hide results
function hideResults() {
    resultsSection.style.display = 'none';
}
