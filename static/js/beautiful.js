/* ========================================
   BEAUTIFUL GENFIT - STUNNING JAVASCRIPT
   ======================================== */

document.addEventListener('DOMContentLoaded', function() {
    console.log('🌟 Beautiful GeneFit Design Loaded!');
    
    // Initialize all beautiful effects
    initScrollAnimations();
    initNavbarEffects();
    initFormEnhancements();
    initButtonEffects();
    initCounterAnimations();
    initParallaxEffects();
    initSmoothScrolling();
});

/* ========================================
   SMOOTH SCROLL ANIMATIONS
   ======================================== */
function initScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                entry.target.classList.add('animated');
            }
        });
    }, observerOptions);
    
    // Observe all animated elements
    document.querySelectorAll('.animate-fade-up').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.8s cubic-bezier(0.4, 0, 0.2, 1), transform 0.8s cubic-bezier(0.4, 0, 0.2, 1)';
        observer.observe(el);
    });
}

/* ========================================
   BEAUTIFUL NAVBAR EFFECTS
   ======================================== */
function initNavbarEffects() {
    const navbar = document.querySelector('.beautiful-navbar');
    if (!navbar) return;
    
    let lastScrollTop = 0;
    
    window.addEventListener('scroll', throttle(function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        // Add scrolled class for styling
        if (scrollTop > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
        
        // Hide/show navbar on scroll
        if (scrollTop > lastScrollTop && scrollTop > 100) {
            navbar.style.transform = 'translateY(-100%)';
        } else {
            navbar.style.transform = 'translateY(0)';
        }
        
        lastScrollTop = scrollTop;
    }, 10));
    
    // Add hover effects to nav links
    document.querySelectorAll('.beautiful-nav-link').forEach(link => {
        link.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });
        
        link.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
}

/* ========================================
   ENHANCED FORM EFFECTS
   ======================================== */
function initFormEnhancements() {
    // Beautiful input focus effects
    document.querySelectorAll('.beautiful-input').forEach(input => {
        // Create floating label effect
        const label = input.previousElementSibling;
        
        input.addEventListener('focus', function() {
            this.style.borderColor = 'var(--primary-500)';
            this.style.boxShadow = '0 0 0 4px rgba(59, 130, 246, 0.1)';
            this.style.transform = 'scale(1.02)';
            
            if (label && label.classList.contains('beautiful-label')) {
                label.style.color = 'var(--primary-600)';
                label.style.transform = 'translateY(-2px)';
            }
        });
        
        input.addEventListener('blur', function() {
            if (!this.value) {
                this.style.borderColor = '';
                this.style.boxShadow = '';
                this.style.transform = '';
                
                if (label && label.classList.contains('beautiful-label')) {
                    label.style.color = '';
                    label.style.transform = '';
                }
            }
        });
        
        input.addEventListener('input', function() {
            if (this.value.trim()) {
                this.style.borderColor = 'var(--success-500)';
                this.style.boxShadow = '0 0 0 4px rgba(16, 185, 129, 0.1)';
                this.parentElement.classList.add('has-value');
                
                // Add success checkmark
                let checkmark = this.parentElement.querySelector('.input-checkmark');
                if (!checkmark) {
                    checkmark = document.createElement('i');
                    checkmark.className = 'fas fa-check input-checkmark';
                    checkmark.style.cssText = `
                        position: absolute;
                        right: 15px;
                        top: 50%;
                        transform: translateY(-50%);
                        color: var(--success-500);
                        opacity: 0;
                        transition: opacity 0.3s ease;
                    `;
                    this.parentElement.style.position = 'relative';
                    this.parentElement.appendChild(checkmark);
                }
                checkmark.style.opacity = '1';
            } else {
                this.parentElement.classList.remove('has-value');
                const checkmark = this.parentElement.querySelector('.input-checkmark');
                if (checkmark) {
                    checkmark.style.opacity = '0';
                }
            }
        });
    });
    
    // Form submission effects
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn && !submitBtn.disabled) {
                const originalText = submitBtn.innerHTML;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processing...';
                submitBtn.disabled = true;
                submitBtn.style.background = 'var(--gray-400)';
                
                // Add loading animation to form
                this.style.opacity = '0.7';
                this.style.pointerEvents = 'none';
                
                // Re-enable after 8 seconds as fallback
                setTimeout(() => {
                    submitBtn.innerHTML = originalText;
                    submitBtn.disabled = false;
                    submitBtn.style.background = '';
                    this.style.opacity = '';
                    this.style.pointerEvents = '';
                }, 8000);
            }
        });
    });
}

/* ========================================
   BEAUTIFUL BUTTON EFFECTS
   ======================================== */
function initButtonEffects() {
    // Add ripple effect to all beautiful buttons
    document.querySelectorAll('.beautiful-btn').forEach(btn => {
        btn.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-3px)';
            this.style.boxShadow = 'var(--shadow-2xl)';
        });
        
        btn.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '';
        });
        
        btn.addEventListener('mousedown', function() {
            this.style.transform = 'translateY(-1px) scale(0.98)';
        });
        
        btn.addEventListener('mouseup', function() {
            this.style.transform = 'translateY(-3px) scale(1)';
        });
        
        // Add click ripple effect
        btn.addEventListener('click', function(e) {
            createRipple(e, this);
        });
    });
}

/* ========================================
   RIPPLE EFFECT
   ======================================== */
function createRipple(event, element) {
    const circle = document.createElement('span');
    const diameter = Math.max(element.clientWidth, element.clientHeight);
    const radius = diameter / 2;
    
    circle.style.width = circle.style.height = `${diameter}px`;
    circle.style.left = `${event.clientX - element.offsetLeft - radius}px`;
    circle.style.top = `${event.clientY - element.offsetTop - radius}px`;
    circle.classList.add('ripple');
    
    const ripple = element.getElementsByClassName('ripple')[0];
    if (ripple) {
        ripple.remove();
    }
    
    element.appendChild(circle);
    
    // Remove ripple after animation
    setTimeout(() => {
        circle.remove();
    }, 600);
}

/* ========================================
   COUNTER ANIMATIONS
   ======================================== */
function initCounterAnimations() {
    const counters = document.querySelectorAll('[data-count]');
    
    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateCounter(entry.target);
                counterObserver.unobserve(entry.target);
            }
        });
    });
    
    counters.forEach(counter => {
        counterObserver.observe(counter);
    });
}

function animateCounter(element) {
    const target = parseInt(element.getAttribute('data-count'));
    const duration = 2000;
    const increment = target / (duration / 16);
    let current = 0;
    
    const timer = setInterval(() => {
        current += increment;
        element.textContent = Math.floor(current);
        
        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
            
            // Add completion effect
            element.style.transform = 'scale(1.1)';
            setTimeout(() => {
                element.style.transform = 'scale(1)';
            }, 200);
        }
    }, 16);
}

/* ========================================
   PARALLAX EFFECTS
   ======================================== */
function initParallaxEffects() {
    const parallaxElements = document.querySelectorAll('.beautiful-hero, .beautiful-stats');
    
    window.addEventListener('scroll', throttle(function() {
        const scrolled = window.pageYOffset;
        
        parallaxElements.forEach(element => {
            const rate = scrolled * -0.5;
            element.style.transform = `translateY(${rate}px)`;
        });
    }, 10));
}

/* ========================================
   SMOOTH SCROLLING
   ======================================== */
function initSmoothScrolling() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                const offsetTop = target.offsetTop - 80; // Account for fixed navbar
                window.scrollTo({
                    top: offsetTop,
                    behavior: 'smooth'
                });
            }
        });
    });
}

/* ========================================
   UTILITY FUNCTIONS
   ======================================== */

// Throttle function for performance
function throttle(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Demo credentials functionality
window.fillDemoCredentials = function() {
    const emailField = document.getElementById('email');
    const passwordField = document.getElementById('password');
    
    if (emailField && passwordField) {
        // Add typing animation
        typeText(emailField, 'demo@genefit.com', 50);
        setTimeout(() => {
            typeText(passwordField, 'demo123', 50);
        }, 1000);
        
        // Show success message
        setTimeout(() => {
            showNotification('Demo credentials filled! Click "Sign In" to continue.', 'success');
        }, 2000);
    }
};

// Typing animation
function typeText(element, text, speed) {
    element.value = '';
    element.focus();
    let i = 0;
    
    const timer = setInterval(() => {
        element.value += text.charAt(i);
        i++;
        
        // Trigger input event for validation
        element.dispatchEvent(new Event('input'));
        
        if (i >= text.length) {
            clearInterval(timer);
            element.blur();
        }
    }, speed);
}

// Beautiful notification system
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `beautiful-notification ${type}`;
    notification.innerHTML = `
        <div style="
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${type === 'success' ? 'var(--success-500)' : type === 'error' ? '#ef4444' : 'var(--primary-500)'};
            color: white;
            padding: 1rem 1.5rem;
            border-radius: var(--radius-xl);
            box-shadow: var(--shadow-xl);
            z-index: 9999;
            transform: translateX(100%);
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            max-width: 300px;
        ">
            <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-triangle' : 'info-circle'} me-2"></i>
            ${message}
        </div>
    `;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.firstElementChild.style.transform = 'translateX(0)';
    }, 100);
    
    // Animate out and remove
    setTimeout(() => {
        notification.firstElementChild.style.transform = 'translateX(100%)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Loading overlay
window.showLoading = function(message = 'Loading...') {
    const overlay = document.createElement('div');
    overlay.id = 'loadingOverlay';
    overlay.innerHTML = `
        <div style="
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);
            backdrop-filter: blur(5px);
            z-index: 9999;
            display: flex;
            align-items: center;
            justify-content: center;
            opacity: 0;
            transition: opacity 0.3s ease;
        ">
            <div style="
                background: white;
                padding: 2rem;
                border-radius: var(--radius-2xl);
                text-align: center;
                box-shadow: var(--shadow-2xl);
                transform: scale(0.9);
                transition: transform 0.3s ease;
            ">
                <div style="
                    width: 40px;
                    height: 40px;
                    border: 4px solid var(--gray-200);
                    border-top: 4px solid var(--primary-500);
                    border-radius: 50%;
                    animation: spin 1s linear infinite;
                    margin: 0 auto 1rem;
                "></div>
                <p style="margin: 0; color: var(--gray-700); font-weight: 500;">${message}</p>
            </div>
        </div>
    `;
    
    document.body.appendChild(overlay);
    
    // Animate in
    setTimeout(() => {
        overlay.firstElementChild.style.opacity = '1';
        overlay.firstElementChild.firstElementChild.style.transform = 'scale(1)';
    }, 100);
};

window.hideLoading = function() {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) {
        overlay.firstElementChild.style.opacity = '0';
        setTimeout(() => {
            overlay.remove();
        }, 300);
    }
};

// Add CSS for animations
const style = document.createElement('style');
style.textContent = `
    .ripple {
        position: absolute;
        border-radius: 50%;
        background-color: rgba(255, 255, 255, 0.6);
        transform: scale(0);
        animation: ripple-animation 0.6s linear;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .beautiful-navbar {
        transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .beautiful-card {
        position: relative;
        overflow: hidden;
    }
    
    .beautiful-btn {
        position: relative;
        overflow: hidden;
    }
    
    .has-value .beautiful-label {
        color: var(--success-600) !important;
        font-weight: 600;
    }
`;
document.head.appendChild(style);

// Initialize page transitions
document.addEventListener('DOMContentLoaded', function() {
    // Add entrance animation to page
    document.body.style.opacity = '0';
    document.body.style.transition = 'opacity 0.5s ease-in-out';
    
    setTimeout(() => {
        document.body.style.opacity = '1';
    }, 100);
});

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl + Enter to submit forms
    if (e.ctrlKey && e.key === 'Enter') {
        const activeForm = document.querySelector('form');
        if (activeForm) {
            activeForm.submit();
        }
    }
    
    // Escape to close overlays
    if (e.key === 'Escape') {
        hideLoading();
    }
});

console.log('✨ Beautiful GeneFit JavaScript initialized successfully!');