// Main JavaScript file for ASTAB

document.addEventListener('DOMContentLoaded', function() {
    console.log('ASTAB application loaded');
    
    // TODO: Add main functionality
});

// Utility functions

/**
 * Fetch data from API
 */
async function fetchAPI(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            }
        };
        
        if (data) {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(`/api${endpoint}`, options);
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Display notification
 */
function showNotification(message, type = 'info') {
    console.log(`[${type.toUpperCase()}] ${message}`);
    // TODO: Implement notification UI
}
