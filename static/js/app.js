/**
 * Main application JavaScript
 */

// Default MAX_FILE_SIZE (will be updated from HTML if available)
let MAX_FILE_SIZE = 100;

// DOM Elements
const fileButton = document.getElementById('fileButton');
const fileInput = document.getElementById('fileInput');
const dropZone = document.getElementById('dropZone');
const previewSection = document.getElementById('previewSection');
const resultsSection = document.getElementById('resultsSection');
const generateBtn = document.getElementById('generateBtn');
const backBtn = document.getElementById('backBtn');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');

let currentFilePath = null;

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    // Set max file size in UI
    const maxSizeElement = document.getElementById('maxSize');
    const maxSizeFooterElement = document.getElementById('maxSizeFooter');
    if (maxSizeElement) maxSizeElement.textContent = MAX_FILE_SIZE + 'MB';
    if (maxSizeFooterElement) maxSizeFooterElement.textContent = MAX_FILE_SIZE + 'MB';

    // Attach event listeners for file upload
    if (fileButton) fileButton.addEventListener('click', () => fileInput.click());
    if (fileInput) fileInput.addEventListener('change', handleFileSelect);

    // Drag and drop
    if (dropZone) {
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });

        dropZone.addEventListener('dragleave', () => {
            dropZone.classList.remove('dragover');
        });

        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                fileInput.files = files;
                handleFileSelect();
            }
        });
    }

    // Generate button
    if (generateBtn) {
        generateBtn.addEventListener('click', async () => {
            if (!currentFilePath) {
                showError('No file loaded');
                return;
            }

            showLoading('Generating analysis...');

            try {
                const response = await fetch('/api/generate-analysis', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        filepath: currentFilePath
                    })
                });

                const data = await response.json();

                if (!response.ok) {
                    showError(data.error || 'Analysis generation failed');
                    hideLoading();
                    return;
                }

                displayResults(data);
                hideLoading();
            } catch (error) {
                showError('Analysis error: ' + error.message);
                hideLoading();
            }
        });
    }

    // Copy code button
    const copyCodeBtn = document.getElementById('copyCodeBtn');
    if (copyCodeBtn) {
        copyCodeBtn.addEventListener('click', () => {
            const code = document.getElementById('codeContent').textContent;
            navigator.clipboard.writeText(code).then(() => {
                showNotification('Code copied to clipboard!');
            });
        });
    }

    // Download code button
    const downloadCodeBtn = document.getElementById('downloadCodeBtn');
    if (downloadCodeBtn) {
        downloadCodeBtn.addEventListener('click', () => {
            const code = document.getElementById('codeContent').textContent;
            const blob = new Blob([code], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'eda_code.py';
            a.click();
            window.URL.revokeObjectURL(url);
        });
    }

    // Back button
    if (backBtn) {
        backBtn.addEventListener('click', () => {
            handleReset();
        });
    }

    // Collapsible functionality
    document.querySelectorAll('.collapsible-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            this.classList.toggle('active');
            this.nextElementSibling.classList.toggle('active');
        });
    });
});

// Handle file selection
async function handleFileSelect() {
    const file = fileInput.files[0];
    if (!file) return;

    hideError();
    showLoading('Uploading file...');

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            showError(data.error || 'Upload failed');
            hideLoading();
            return;
        }

        currentFilePath = data.filepath;
        displayPreview(data);
        hideLoading();
    } catch (error) {
        showError('Upload error: ' + error.message);
        hideLoading();
    }
}

// Display preview
function displayPreview(data) {
    // Update metrics
    document.getElementById('rowCount').textContent = data.shape[0].toLocaleString();
    document.getElementById('colCount').textContent = data.shape[1];
    document.getElementById('fileSize').textContent = data.file_size_kb.toFixed(2) + ' KB';

    // Display data table
    const thead = document.getElementById('tableHead');
    const tbody = document.getElementById('tableBody');
    
    thead.innerHTML = '';
    tbody.innerHTML = '';

    // Header
    const headerRow = document.createElement('tr');
    data.columns.forEach(col => {
        const th = document.createElement('th');
        th.textContent = col;
        headerRow.appendChild(th);
    });
    thead.appendChild(headerRow);

    // Body
    data.preview.forEach(row => {
        const tr = document.createElement('tr');
        data.columns.forEach(col => {
            const td = document.createElement('td');
            const value = row[col];
            td.textContent = value === null ? 'NULL' : String(value).substring(0, 50);
            tr.appendChild(td);
        });
        tbody.appendChild(tr);
    });

    // Columns info
    const columnsList = document.getElementById('columnsList');
    columnsList.innerHTML = '';
    data.columns.forEach(col => {
        const div = document.createElement('div');
        div.style.padding = '8px 0';
        div.innerHTML = `<strong>${col}</strong>: ${data.dtypes[col]}`;
        columnsList.appendChild(div);
    });

    // Missing values
    const missingValues = document.getElementById('missingValues');
    missingValues.innerHTML = '';
    const missingSummary = Object.entries(data.missing_values)
        .filter(([_, count]) => count > 0)
        .map(([col, count]) => {
            const pct = ((count / data.shape[0]) * 100).toFixed(1);
            return `<div style="padding: 8px 0;"><strong>${col}</strong>: ${count} (${pct}%)</div>`;
        })
        .join('');
    
    if (missingSummary) {
        missingValues.innerHTML = missingSummary;
    } else {
        missingValues.innerHTML = '<p>No missing values found</p>';
    }

    // Show preview section, hide results
    previewSection.style.display = 'block';
    resultsSection.style.display = 'none';
    fileInput.value = '';
}

// Display results
function displayResults(data) {
    // Display code
    document.getElementById('codeContent').textContent = data.code;

    // Display insights (with markdown conversion)
    const insightsHtml = markdownToHtml(data.insights);
    document.getElementById('insightsContent').innerHTML = insightsHtml;

    // Show results section, hide preview
    previewSection.style.display = 'none';
    resultsSection.style.display = 'block';

    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

// Reset
function handleReset() {
    currentFilePath = null;
    fileInput.value = '';
    previewSection.style.display = 'none';
    resultsSection.style.display = 'none';
    dropZone.classList.remove('dragover');
    hideError();
}

// UI Helpers
function showLoading(text) {
    document.getElementById('loadingText').textContent = text;
    loadingSpinner.style.display = 'flex';
}

function hideLoading() {
    loadingSpinner.style.display = 'none';
}

function showError(message) {
    errorMessage.textContent = '❌ ' + message;
    errorMessage.style.display = 'block';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function hideError() {
    errorMessage.style.display = 'none';
}

function showNotification(message) {
    const div = document.createElement('div');
    div.textContent = message;
    div.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #10b981;
        color: white;
        padding: 12px 24px;
        border-radius: 8px;
        z-index: 1000;
        animation: slideIn 0.3s ease;
    `;
    document.body.appendChild(div);
    setTimeout(() => div.remove(), 3000);
}

// Simple markdown to HTML converter
function markdownToHtml(markdown) {
    let html = markdown
        // Headers
        .replace(/^### (.*?)$/gm, '<h3>$1</h3>')
        .replace(/^## (.*?)$/gm, '<h2>$1</h2>')
        .replace(/^# (.*?)$/gm, '<h1>$1</h1>')
        // Bold
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/__(.*?)__/g, '<strong>$1</strong>')
        // Italic
        .replace(/\*(.*?)\*/g, '<em>$1</em>')
        .replace(/_(.*?)_/g, '<em>$1</em>')
        // Inline code
        .replace(/`(.*?)`/g, '<code>$1</code>')
        // Code blocks
        .replace(/```(.*?)```/gs, '<pre><code>$1</code></pre>')
        // Lists
        .replace(/^\* (.*?)$/gm, '<li>$1</li>')
        .replace(/^- (.*?)$/gm, '<li>$1</li>')
        .replace(/^(\d+)\. (.*?)$/gm, '<li>$2</li>')
        // Line breaks
        .replace(/\n\n/g, '</p><p>')
        .replace(/\n/g, '<br>');

    // Wrap lists
    html = html.replace(/(<li>.*?<\/li>)/gs, '<ul>$1</ul>');
    html = html.replace(/<\/ul>\s*<ul>/g, '');

    return '<p>' + html + '</p>';
}

// CSS animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
`;
document.head.appendChild(style);
