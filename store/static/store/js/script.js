// Simple E-commerce Store JavaScript

document.addEventListener('DOMContentLoaded', function() {
    console.log('Simple E-commerce Store loaded');

    // Add smooth scrolling for anchor links
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Add loading animation for buttons
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            if (this.tagName === 'A' && this.getAttribute('href')) {
                this.style.opacity = '0.7';
                this.textContent = 'Loading...';
            }
        });
    });

    // Category filter active state
    const categoryButtons = document.querySelectorAll('.category-btn');
    const currentUrl = window.location.href;
    categoryButtons.forEach(button => {
        if (currentUrl.includes(button.getAttribute('href'))) {
            button.classList.add('active');
        }
    });

    // Form validation for auth forms
    const authForms = document.querySelectorAll('.auth-form form');
    authForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = form.querySelectorAll('input[required]');
            let isValid = true;
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    input.style.borderColor = '#dc3545';
                    isValid = false;
                } else {
                    input.style.borderColor = '#28a745';
                }
            });
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });

    // Reset input border color on focus
    const inputs = document.querySelectorAll('input');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.style.borderColor = '#007bff';
        });
    });

    // Add confirmation for checkout
    const checkoutButton = document.querySelector('a[href*="checkout"]');
    if (checkoutButton) {
        checkoutButton.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to proceed with the checkout?')) {
                e.preventDefault();
            }
        });
    }

    // Add animation for product cards on hover
    const productCards = document.querySelectorAll('.product-card');
    productCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px) scale(1.02)';
        });
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });

    // Auto-hide messages after 5 seconds
    const messages = document.querySelectorAll('.alert');
    messages.forEach(message => {
        setTimeout(() => {
            message.style.opacity = '0';
            setTimeout(() => {
                message.remove();
            }, 300);
        }, 5000);
    });
});
