/* app/static/js/main.js */

document.addEventListener('DOMContentLoaded', () => {
    // Initialize component functionalities
    initFlashAlerts();
    initDeleteConfirmations();
});

/**
 * Automatically dismisses flash notification alerts after a set timeout,
 * or allows manual closure via the close button.
 */
function initFlashAlerts() {
    const flashBanner = document.getElementById('flash-banner');
    if (flashBanner) {
        // Automatically trigger fade-out animation after 4 seconds
        setTimeout(() => {
            flashBanner.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            flashBanner.style.opacity = '0';
            flashBanner.style.transform = 'translateY(-10px)';
            
            // Remove completely from DOM once animation finishes
            setTimeout(() => {
                flashBanner.remove();
            }, 500);
        }, 4000);
    }
}

/**
 * Binds browser-native confirmation dialogue boxes to all delete action forms
 * to prevent accidental loss of data.
 */
function initDeleteConfirmations() {
    const deleteForms = document.querySelectorAll('.delete-note-form');
    
    deleteForms.forEach(form => {
        form.addEventListener('submit', (event) => {
            // Fetch the note title from the current card context for custom messaging
            const noteCard = form.closest('.note-card-item');
            const noteTitle = noteCard 
                ? noteCard.querySelector('.card-title-text').textContent.trim() 
                : 'this note';
                
            const confirmed = confirm(`Are you sure you want to delete "${noteTitle}"?\nThis action cannot be undone.`);
            
            // Abort submission if user hits cancel
            if (!confirmed) {
                event.preventDefault();
            }
        });
    });
}