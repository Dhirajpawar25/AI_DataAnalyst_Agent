/**
 * AI Data Analyst - Streamlit-like Design
 * Main Application JavaScript
 */

let MAX_FILE_SIZE = 50;
let currentFilePath = null;

// Initialize on DOM Load
document.addEventListener('DOMContentLoaded', initializeApp);

function initializeApp() {
    setupMobileMenu();
    setupTabNavigation();
    setupFileHandlers();
    setupExpanders();
    setupSliders();
    setupButtons();
}

// ==================== MOBILE MENU ====================
function setupMobileMenu() {
    const mobileMenuToggle = document.getElementById('mobileMenuToggle');
    const sidebar = document.querySelector('.sidebar');
    
    if (!mobileMenuToggle || !sidebar) return;
    
    // Show menu toggle on mobile
    function updateMobileMenuToggle() {
        if (window.innerWidth <= 768) {
            mobileMenuToggle.style.display = 'block';
        } else {
            mobileMenuToggle.style.display = 'none';
            sidebar.classList.remove('mobile-open');
        }
    }
    
    // Initial check
    updateMobileMenuToggle();
    
    // Listen for window resize
    window.addEventListener('resize', updateMobileMenuToggle);
    
    // Toggle menu
    mobileMenuToggle.addEventListener('click', (e) => {
        e.preventDefault();
        sidebar.classList.toggle('mobile-open');
    });
    
    // Close menu when nav link is clicked
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            sidebar.classList.remove('mobile-open');
        });
    });
}

// ==================== TAB NAVIGATION ====================
function setupTabNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const tabName = link.getAttribute('data-tab');
            switchTab(tabName);
        });
    });
}

function switchTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-pane').forEach(pane => {
        pane.classList.remove('active');
    });
    
    // Remove active from all nav links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
    });
    
    // Show selected tab
    const tabElement = document.getElementById(tabName + '-tab');
    if (tabElement) {
        tabElement.classList.add('active');
    }
    
    // Set active nav link
    const navLink = document.querySelector(`[data-tab="${tabName}"]`);
    if (navLink) {
        navLink.classList.add('active');
    }
}

// ==================== FILE UPLOAD ====================
function setupFileHandlers() {
    const fileButton = document.getElementById('fileButton');
    const fileInput = document.getElementById('fileInput');
    const dropZone = document.getElementById('dropZone');

    if (fileButton) {
        fileButton.addEventListener('click', () => fileInput.click());
    }

    if (fileInput) {
        fileInput.addEventListener('change', handleFileSelect);
    }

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
}

async function handleFileSelect() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    if (!file) return;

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
            showNotification(data.error || 'Upload failed', 'error');
            hideLoading();
            return;
        }

        currentFilePath = data.filepath;
        displayPreview(data);
        hideLoading();
        showNotification('File uploaded successfully!', 'success');
    } catch (error) {
        showNotification('Upload error: ' + error.message, 'error');
        hideLoading();
    }
}

function displayPreview(data) {
    // Update metrics
    document.getElementById('rowCount').textContent = data.shape[0].toLocaleString();
    document.getElementById('colCount').textContent = data.shape[1];
    document.getElementById('fileSize').textContent = data.file_size_kb.toFixed(2) + ' KB';
    document.getElementById('qualityScore').textContent = '✓ Good';

    // Display data table
    const thead = document.getElementById('tableHead');
    const tbody = document.getElementById('tableBody');
    
    thead.innerHTML = '';
    tbody.innerHTML = '';

    // Header row
    const headerRow = document.createElement('tr');
    data.columns.forEach(col => {
        const th = document.createElement('th');
        th.textContent = col;
        headerRow.appendChild(th);
    });
    thead.appendChild(headerRow);

    // Data rows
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
        div.className = 'info-item';
        div.innerHTML = `<div class="info-label">${col}</div><div class="info-value">${data.dtypes[col]}</div>`;
        columnsList.appendChild(div);
    });

    // Missing values
    const missingValues = document.getElementById('missingValues');
    missingValues.innerHTML = '';
    const hasMissing = Object.values(data.missing_values).some(v => v > 0);
    
    if (hasMissing) {
        Object.entries(data.missing_values).forEach(([col, count]) => {
            if (count > 0) {
                const pct = ((count / data.shape[0]) * 100).toFixed(1);
                const div = document.createElement('div');
                div.className = 'info-item';
                div.innerHTML = `<div class="info-label">${col}</div><div class="info-value">${count} values (${pct}%)</div>`;
                missingValues.appendChild(div);
            }
        });
    } else {
        const div = document.createElement('div');
        div.className = 'info-item';
        div.innerHTML = '<div class="info-label">✓ No missing values found</div>';
        missingValues.appendChild(div);
    }

    // Show preview section
    document.getElementById('previewSection').style.display = 'block';
    document.getElementById('fileInput').value = '';
}

// ==================== ANALYSIS & RESULTS ====================
function setupButtons() {
    const generateBtn = document.getElementById('generateBtn');
    const copyCodeBtn = document.getElementById('copyCodeBtn');
    const downloadCodeBtn = document.getElementById('downloadCodeBtn');

    if (generateBtn) {
        generateBtn.addEventListener('click', generateAnalysis);
    }

    if (copyCodeBtn) {
        copyCodeBtn.addEventListener('click', () => {
            const code = document.getElementById('codeContent').textContent;
            navigator.clipboard.writeText(code).then(() => {
                showNotification('Code copied to clipboard!', 'success');
            });
        });
    }

    if (downloadCodeBtn) {
        downloadCodeBtn.addEventListener('click', () => {
            const code = document.getElementById('codeContent').textContent;
            const blob = new Blob([code], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'analysis_code.py';
            a.click();
            window.URL.revokeObjectURL(url);
            showNotification('Code downloaded!', 'success');
        });
    }
}

async function generateAnalysis() {
    if (!currentFilePath) {
        showNotification('No file loaded', 'error');
        return;
    }

    showLoading('Generating analysis... This may take 30-120 seconds on first run');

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
            let errorMsg = data.error || 'Analysis failed';
            let details = data.details || '';
            
            // Provide helpful error messages based on status
            if (response.status === 503) {
                errorMsg = '⚠️ Ollama is not running';
                details = 'Please start Ollama with: ollama serve (in a terminal)';
            } else if (response.status === 504) {
                errorMsg = '⏱️ Analysis took too long';
                details = 'Try with a smaller CSV file or increase timeout in config.py';
            } else if (response.status === 502) {
                errorMsg = '❌ Ollama connection failed';
                details = 'Make sure Ollama is running on port 11434';
            }
            
            const fullMsg = details ? errorMsg + '\n\n' + details : errorMsg;
            showNotification(fullMsg, 'error');
            hideLoading();
            return;
        }

        displayResults(data);
        switchTab('results');
        hideLoading();
        showNotification('✅ Analysis generated successfully!', 'success');
    } catch (error) {
        showNotification('❌ Connection error: ' + error.message + '\nMake sure Flask server is running', 'error');
        console.error('Full error:', error);
        hideLoading();
    }
}

function displayResults(data) {
    // Display generated code
    document.getElementById('codeContent').textContent = data.code;

    // Parse and display insights with better formatting
    parseAndDisplayInsights(data.insights);

    // Show results section
    document.getElementById('resultsSection').style.display = 'block';
    document.getElementById('noResultsPlaceholder').style.display = 'none';
}

function parseAndDisplayInsights(insightsText) {
    const insightsContainer = document.getElementById('insights');
    insightsContainer.innerHTML = '';

    // Split by major headers (## or ###)
    const sections = insightsText.split(/\n(?=[#]{2,3}\s)/);
    
    sections.forEach((section, index) => {
        const lines = section.trim().split('\n');
        if (lines.length === 0) return;

        // Extract title
        const titleLine = lines[0];
        const titleMatch = titleLine.match(/^#+\s(.+)$/);
        const title = titleMatch ? titleMatch[1].trim() : '';

        if (!title) return;

        // Get content lines
        const contentLines = lines.slice(1).map(l => l.trim()).filter(l => l);

        // Create section element
        const sectionDiv = document.createElement('div');
        sectionDiv.className = 'insight-section';

        // Add title
        const titleDiv = document.createElement('div');
        titleDiv.className = 'insight-title';
        titleDiv.innerHTML = `<span class="insight-title-icon">💡</span>${title}`;
        sectionDiv.appendChild(titleDiv);

        // Parse content
        const itemsDiv = document.createElement('div');
        itemsDiv.className = 'insight-items';

        let itemNumber = 1;
        let currentContent = '';

        contentLines.forEach(line => {
            // Check if line starts with number (numbered list)
            const numberedMatch = line.match(/^\d+\.\s(.+)$/);
            
            if (numberedMatch || line.match(/^[-*]\s/)) {
                // This is a list item
                const content = numberedMatch ? numberedMatch[1] : line.replace(/^[-*]\s/, '');
                
                const itemDiv = document.createElement('div');
                itemDiv.className = 'insight-item';

                let itemHTML = `<div class="insight-item-number">${itemNumber}</div>`;
                itemHTML += `<div class="insight-item-content">`;

                // Check if content has a title (ends with colon before description)
                const titleMatch = content.match(/^([^:]+):\s*(.+)$/);
                if (titleMatch) {
                    itemHTML += `<div class="insight-item-title">${titleMatch[1]}</div>`;
                    itemHTML += `<div class="insight-item-description">${titleMatch[2]}</div>`;
                } else {
                    itemHTML += `<div class="insight-item-description">${content}</div>`;
                }

                itemHTML += `</div>`;
                itemDiv.innerHTML = itemHTML;
                itemsDiv.appendChild(itemDiv);
                itemNumber++;
            } else if (line && !line.startsWith('#')) {
                // Regular paragraph - add to current content
                currentContent += line + ' ';
            }
        });

        // Add any remaining paragraph content
        if (currentContent.trim()) {
            const paraDiv = document.createElement('div');
            paraDiv.className = 'insight-item';
            paraDiv.innerHTML = `<div class="insight-item-content"><div class="insight-item-description">${currentContent.trim()}</div></div>`;
            itemsDiv.appendChild(paraDiv);
        }

        sectionDiv.appendChild(itemsDiv);
        insightsContainer.appendChild(sectionDiv);
    });

    // If no sections were created, fall back to markdown rendering
    if (insightsContainer.children.length === 0) {
        const insightsHtml = markdownToHtml(insightsText);
        insightsContainer.innerHTML = insightsHtml;
    }
}

// ==================== EXPANDERS ====================
function setupExpanders() {
    const expanders = document.querySelectorAll('.expander-header');
    expanders.forEach(header => {
        header.addEventListener('click', function() {
            const expander = this.closest('.expander');
            const isOpen = expander.classList.contains('open');
            
            // Close all expanders
            document.querySelectorAll('.expander').forEach(exp => {
                exp.classList.remove('open');
            });
            
            // Open this one if it was closed
            if (!isOpen) {
                expander.classList.add('open');
            }
        });
    });
}

// ==================== SLIDERS ====================
function setupSliders() {
    const slider = document.querySelector('.slider');
    const sidebarMaxSize = document.getElementById('sidebarMaxSize');
    const maxSize = document.getElementById('maxSize');
    
    if (slider) {
        slider.addEventListener('input', (e) => {
            MAX_FILE_SIZE = parseInt(e.target.value);
            if (sidebarMaxSize) sidebarMaxSize.textContent = MAX_FILE_SIZE;
            if (maxSize) maxSize.textContent = MAX_FILE_SIZE;
        });
    }
}

// ==================== UI HELPERS ====================
function showLoading(text) {
    const spinner = document.getElementById('loadingSpinner');
    if (spinner) {
        spinner.querySelector('p').textContent = text;
        spinner.style.display = 'flex';
    }
}

function hideLoading() {
    const spinner = document.getElementById('loadingSpinner');
    if (spinner) {
        spinner.style.display = 'none';
    }
}

function showNotification(message, type = 'success') {
    const notification = document.getElementById('notification');
    if (notification) {
        notification.textContent = message;
        notification.className = `notification notification-${type} show`;
        
        setTimeout(() => {
            notification.classList.remove('show');
        }, 4000);
    }
}

function markdownToHtml(markdown) {
    let html = markdown
        .replace(/^### (.*?)$/gm, '<h3>$1</h3>')
        .replace(/^## (.*?)$/gm, '<h2>$1</h2>')
        .replace(/^# (.*?)$/gm, '<h1>$1</h1>')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/__(.*?)__/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>')
        .replace(/_(.*?)_/g, '<em>$1</em>')
        .replace(/`(.*?)`/g, '<code>$1</code>')
        .replace(/```(.*?)```/gs, '<pre><code>$1</code></pre>')
        .replace(/^\* (.*?)$/gm, '<li>$1</li>')
        .replace(/^- (.*?)$/gm, '<li>$1</li>')
        .replace(/^(\d+)\. (.*?)$/gm, '<li>$2</li>')
        .replace(/\n\n/g, '</p><p>')
        .replace(/\n/g, '<br>');
    
    html = html.replace(/(<li>.*?<\/li>)/gs, '<ul>$1</ul>');
    html = html.replace(/<\/ul>\s*<ul>/g, '');
    
    return '<p>' + html + '</p>';
}
