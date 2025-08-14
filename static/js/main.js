// Main JavaScript functionality
document.addEventListener('DOMContentLoaded', function() {
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            alert.style.opacity = '0';
            setTimeout(function() {
                alert.remove();
            }, 500);
        }, 5000);
    });

    // Character counter for textareas
    const textareas = document.querySelectorAll('textarea');
    textareas.forEach(function(textarea) {
        const maxLength = textarea.getAttribute('maxlength');
        if (maxLength) {
            const counter = document.createElement('small');
            counter.className = 'text-muted';
            counter.style.float = 'right';
            textarea.parentNode.appendChild(counter);
            
            function updateCounter() {
                const remaining = maxLength - textarea.value.length;
                counter.textContent = `${remaining} characters remaining`;
                if (remaining < 20) {
                    counter.className = 'text-danger';
                } else {
                    counter.className = 'text-muted';
                }
            }
            
            textarea.addEventListener('input', updateCounter);
            updateCounter();
        }
    });

    // Hashtag detection in real-time
    const tweetDesc = document.getElementById('tdesc');
    if (tweetDesc) {
        tweetDesc.addEventListener('input', function() {
            const text = this.value;
            const hashtags = text.match(/#\w+/g);
            
            // Remove existing hashtag display
            const existingDisplay = document.getElementById('hashtag-display');
            if (existingDisplay) {
                existingDisplay.remove();
            }
            
            if (hashtags) {
                const display = document.createElement('div');
                display.id = 'hashtag-display';
                display.className = 'alert alert-info mt-2';
                display.innerHTML = '<strong>Detected Hashtags:</strong> ' + hashtags.join(', ');
                this.parentNode.appendChild(display);
            }
        });
    }

    // Sentiment analysis preview
    const reviewTextarea = document.getElementById('review');
    if (reviewTextarea) {
        reviewTextarea.addEventListener('input', function() {
            const text = this.value.toLowerCase();
            const words = text.split(' ');
            
            let sentiment = 'Neutral';
            
            for (const word of words) {
                if (['good', 'nice', 'better', 'best', 'excellent', 'extraordinary', 'happy', 'won', 'love', 'great'].includes(word)) {
                    sentiment = 'Positive';
                    break;
                } else if (['worst', 'waste', 'poor', 'error', 'improve', 'bad'].includes(word)) {
                    sentiment = 'Negative';
                    break;
                } else if (['fuck', 'booms', 'suck', 'hottie', 'babe', 'beefy', 'hot'].includes(word)) {
                    sentiment = 'Sexual';
                    break;
                } else if (['shut up', 'blast', 'kill', 'shoot', 'kick', 'murder'].includes(word)) {
                    sentiment = 'Offensive';
                    break;
                } else if (['ridicules', 'nasty', 'horrible', 'bore', 'unhappy'].includes(word)) {
                    sentiment = 'Hateful';
                    break;
                } else if (['stupid', 'bastard', 'brutal', 'blady'].includes(word)) {
                    sentiment = 'Vulgar';
                    break;
                }
            }
            
            // Remove existing sentiment display
            const existingDisplay = document.getElementById('sentiment-preview');
            if (existingDisplay) {
                existingDisplay.remove();
            }
            
            if (text.trim() && sentiment !== 'Neutral') {
                const display = document.createElement('div');
                display.id = 'sentiment-preview';
                display.className = `alert alert-warning mt-2`;
                display.innerHTML = `<strong>Sentiment Preview:</strong> ${sentiment}`;
                this.parentNode.appendChild(display);
            }
        });
    }

    // Smooth scrolling for anchor links
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Form validation enhancement
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(function(field) {
                if (!field.value.trim()) {
                    field.classList.add('is-invalid');
                    isValid = false;
                } else {
                    field.classList.remove('is-invalid');
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });

    // Loading spinner for form submissions
    const submitButtons = document.querySelectorAll('button[type="submit"]');
    submitButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            const form = this.closest('form');
            if (form && form.checkValidity()) {
                this.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Processing...';
                this.disabled = true;
            }
        });
    });
});

// Utility functions
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;
    
    const container = document.querySelector('.container');
    container.insertBefore(alertDiv, container.firstChild);
    
    setTimeout(function() {
        alertDiv.remove();
    }, 5000);
}

function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

// Real-time updates (if needed)
function updateStats() {
    // This function could be used to fetch and update statistics in real-time
    // Implementation would depend on specific requirements
}
/* Show a small spinner while any form is being submitted */
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', ev => {
      const btn = form.querySelector('button[type="submit"]');
      if (btn) {
        btn.disabled = true;
        btn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Processing…';
      }
    });
  });
});
