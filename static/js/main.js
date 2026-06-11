/**
 * Spam Shield AI - Main JavaScript
 * Frontend functionality and interactivity
 */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips and popovers
    initializeBootstrapComponents();
    
    // Setup event listeners
    setupEventListeners();
    
    // Load dynamic data if on dashboard
    if (window.location.pathname.includes('dashboard')) {
        loadDashboardStats();
    }
});

/**
 * Initialize Bootstrap tooltips and popovers
 */
function initializeBootstrapComponents() {
    // Tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

/**
 * Setup global event listeners
 */
function setupEventListeners() {
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

/**
 * Load dashboard statistics via AJAX
 */
function loadDashboardStats() {
    const statsUrl = '/api/dashboard-stats';
    
    fetch(statsUrl)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                updateDashboardStats(data);
            }
        })
        .catch(error => console.error('Error loading stats:', error));
}

/**
 * Update dashboard statistics
 */
function updateDashboardStats(data) {
    // Update stat numbers with animation
    animateCounter('.stat-number:nth-child(1)', parseInt(data.total_analyses), 1000);
    animateCounter('.stat-number:nth-child(2)', parseInt(data.total_spam), 1000);
    animateCounter('.stat-number:nth-child(3)', parseInt(data.total_safe), 1000);
    animateCounter('.stat-number:nth-child(4)', parseFloat(data.spam_percentage), 1000);
}

/**
 * Animate counter from 0 to target value
 */
function animateCounter(selector, targetValue, duration = 1000) {
    const element = document.querySelector(selector);
    if (!element) return;

    const startValue = 0;
    const startTime = Date.now();

    function update() {
        const elapsed = Date.now() - startTime;
        const progress = Math.min(elapsed / duration, 1);
        
        let currentValue;
        if (typeof targetValue === 'number' && targetValue % 1 !== 0) {
            // Float value
            currentValue = (startValue + (targetValue - startValue) * progress).toFixed(1);
        } else {
            // Integer value
            currentValue = Math.floor(startValue + (targetValue - startValue) * progress);
        }

        element.textContent = currentValue;

        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }

    update();
}

/**
 * Format file size for display
 */
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

/**
 * Debounce function for input handlers
 */
function debounce(func, delay) {
    let timeoutId;
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func.apply(this, args), delay);
    };
}

/**
 * Throttle function for scroll/resize handlers
 */
function throttle(func, delay) {
    let lastCall = 0;
    return function(...args) {
        const now = Date.now();
        if (now - lastCall >= delay) {
            lastCall = now;
            return func.apply(this, args);
        }
    };
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    const toastContainer = document.getElementById('toastContainer') || createToastContainer();
    toastContainer.insertAdjacentHTML('beforeend', toastHTML);
    
    const toastElement = toastContainer.querySelector('.toast:last-child');
    const toast = new bootstrap.Toast(toastElement);
    toast.show();
    
    toastElement.addEventListener('hidden.bs.toast', () => {
        toastElement.remove();
    });
}

/**
 * Create toast container if it doesn't exist
 */
function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toastContainer';
    container.style.position = 'fixed';
    container.style.top = '20px';
    container.style.right = '20px';
    container.style.zIndex = '9999';
    document.body.appendChild(container);
    return container;
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text) {
    if (navigator.clipboard) {
        navigator.clipboard.writeText(text).then(() => {
            showToast('Copied to clipboard!', 'success');
        }).catch(() => {
            fallbackCopyToClipboard(text);
        });
    } else {
        fallbackCopyToClipboard(text);
    }
}

/**
 * Fallback copy to clipboard for older browsers
 */
function fallbackCopyToClipboard(text) {
    const textarea = document.createElement('textarea');
    textarea.value = text;
    document.body.appendChild(textarea);
    textarea.select();
    document.execCommand('copy');
    document.body.removeChild(textarea);
    showToast('Copied to clipboard!', 'success');
}

/**
 * Format date time string
 */
function formatDateTime(dateString) {
    const options = {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

/**
 * Validate email format
 */
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

/**
 * Clear form fields
 */
function clearForm(formSelector) {
    const form = document.querySelector(formSelector);
    if (form) {
        form.reset();
    }
}

/**
 * Show loading spinner
 */
function showLoading(element) {
    element.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading...';
    element.disabled = true;
}

/**
 * Hide loading spinner
 */
function hideLoading(element, text = '') {
    element.innerHTML = text || element.dataset.originalText || 'Submit';
    element.disabled = false;
}

/**
 * Handle API errors
 */
function handleApiError(error) {
    console.error('API Error:', error);
    if (error.response) {
        // Server responded with error status
        const status = error.response.status;
        const data = error.response.data;
        
        if (status === 401) {
            showToast('Session expired. Please login again.', 'danger');
            setTimeout(() => {
                window.location.href = '/login';
            }, 2000);
        } else if (status === 403) {
            showToast('You do not have permission to access this resource.', 'danger');
        } else if (status === 404) {
            showToast('Resource not found.', 'danger');
        } else if (status === 500) {
            showToast('Server error. Please try again later.', 'danger');
        } else {
            showToast(data.message || 'An error occurred.', 'danger');
        }
    } else if (error.request) {
        showToast('No response from server. Check your connection.', 'danger');
    } else {
        showToast('An error occurred: ' + error.message, 'danger');
    }
}

/**
 * Lazy load images
 */
function initLazyLoading() {
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.add('loaded');
                    imageObserver.unobserve(img);
                }
            });
        });

        document.querySelectorAll('img[data-src]').forEach(img => imageObserver.observe(img));
    }
}

/**
 * Confirm action dialog
 */
function confirmAction(message, onConfirm, onCancel = null) {
    if (confirm(message)) {
        onConfirm();
    } else if (onCancel) {
        onCancel();
    }
}

/**
 * Export table to CSV
 */
function exportTableToCSV(tableId, filename = 'export.csv') {
    const table = document.getElementById(tableId);
    if (!table) return;

    let csv = [];
    const rows = table.querySelectorAll('tr');

    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const rowData = [];
        cols.forEach(col => {
            rowData.push('"' + col.textContent.trim().replace(/"/g, '""') + '"');
        });
        csv.push(rowData.join(','));
    });

    downloadCSV(csv.join('\n'), filename);
}

/**
 * Download CSV file
 */
function downloadCSV(csv, filename) {
    const csvFile = new Blob([csv], { type: 'text/csv' });
    const downloadLink = document.createElement('a');
    downloadLink.href = URL.createObjectURL(csvFile);
    downloadLink.download = filename;
    document.body.appendChild(downloadLink);
    downloadLink.click();
    document.body.removeChild(downloadLink);
}

/**
 * Initialize chart helpers
 */
const ChartHelper = {
    defaultOptions: {
        responsive: true,
        maintainAspectRatio: true,
        plugins: {
            legend: {
                labels: {
                    color: '#a0aec0',
                    font: {
                        size: 12,
                        weight: 'bold'
                    }
                }
            }
        },
        scales: {
            y: {
                ticks: { color: '#a0aec0' },
                grid: { color: 'rgba(124, 58, 237, 0.1)' }
            },
            x: {
                ticks: { color: '#a0aec0' },
                grid: { color: 'rgba(124, 58, 237, 0.1)' }
            }
        }
    }
};

/**
 * Password strength indicator
 */
function checkPasswordStrength(password) {
    let strength = 0;
    const feedback = [];

    if (password.length >= 8) strength++;
    else feedback.push('At least 8 characters');

    if (password.length >= 12) strength++;

    if (/[a-z]/.test(password)) strength++;
    else feedback.push('Lowercase letter');

    if (/[A-Z]/.test(password)) strength++;
    else feedback.push('Uppercase letter');

    if (/[0-9]/.test(password)) strength++;
    else feedback.push('Number');

    if (/[^a-zA-Z0-9]/.test(password)) strength++;
    else feedback.push('Special character');

    return {
        strength: Math.min(strength, 5),
        feedback: feedback,
        score: (strength / 6) * 100
    };
}

/**
 * Initialize password strength meter
 */
function initPasswordStrengthMeter(inputSelector, meterSelector) {
    const input = document.querySelector(inputSelector);
    const meter = document.querySelector(meterSelector);

    if (!input || !meter) return;

    input.addEventListener('input', function() {
        const result = checkPasswordStrength(this.value);
        const colors = ['danger', 'warning', 'info', 'primary', 'success'];
        const labels = ['Very Weak', 'Weak', 'Fair', 'Good', 'Strong'];

        if (this.value) {
            meter.style.width = result.score + '%';
            meter.className = 'progress-bar bg-' + colors[result.strength];
            meter.textContent = labels[result.strength];
        } else {
            meter.style.width = '0%';
            meter.textContent = '';
        }
    });
}

// Export functions for global use
window.SpamShield = {
    showToast,
    copyToClipboard,
    confirmAction,
    exportTableToCSV,
    checkPasswordStrength,
    validateEmail,
    clearForm,
    formatDateTime,
    formatFileSize
};
