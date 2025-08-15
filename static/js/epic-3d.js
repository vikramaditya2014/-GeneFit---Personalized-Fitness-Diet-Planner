/* ========================================
   EPIC 3D GENFIT - JAVASCRIPT EFFECTS
   ======================================== */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all epic effects
    initParticles();
    initScrollAnimations();
    initFormEffects();
    initLoadingEffects();
    initNavbarEffects();
    initMatrixRain();
    initCyberGrid();
    initEnergyOrbs();
    
    console.log('🧬 GeneFit Epic 3D Effects Loaded!');
    console.log('🚀 Welcome to the future of personalized health!');
});

/* ========================================
   FLOATING PARTICLES SYSTEM
   ======================================== */
function initParticles() {
    const particlesContainer = document.getElementById('particles');
    if (!particlesContainer) return;
    
    const particleCount = 50;
    
    for (let i = 0; i < particleCount; i++) {
        createParticle(particlesContainer);
    }
}

function createParticle(container) {
    const particle = document.createElement('div');
    particle.className = 'particle';
    
    // Random position
    particle.style.left = Math.random() * 100 + '%';
    particle.style.top = Math.random() * 100 + '%';
    
    // Random animation delay
    particle.style.animationDelay = Math.random() * 6 + 's';
    
    // Random size
    const size = Math.random() * 3 + 1;
    particle.style.width = size + 'px';
    particle.style.height = size + 'px';
    
    container.appendChild(particle);
    
    // Remove and recreate particle after animation
    setTimeout(() => {
        if (particle.parentNode) {
            particle.remove();
            createParticle(container);
        }
    }, (Math.random() * 6 + 6) * 1000);
}

/* ========================================
   SCROLL ANIMATIONS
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
            }
        });
    }, observerOptions);
    
    // Observe all animated elements
    document.querySelectorAll('.animate-fade-in, .animate-slide-in, .animate-zoom-in, .animate-rotate-in').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(50px)';
        observer.observe(el);
    });
}

/* ========================================
   FORM EFFECTS
   ======================================== */
function initFormEffects() {
    // Epic input focus effects
    document.querySelectorAll('.epic-input').forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.classList.add('focused');
            createInputRipple(this);
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.classList.remove('focused');
        });
        
        input.addEventListener('input', function() {
            if (this.value) {
                this.parentElement.classList.add('has-value');
            } else {
                this.parentElement.classList.remove('has-value');
            }
        });
    });
    
    // Password toggle functionality
    const togglePassword = document.getElementById('togglePassword');
    if (togglePassword) {
        togglePassword.addEventListener('click', function() {
            const passwordField = document.getElementById('password');
            const icon = this.querySelector('i');
            
            if (passwordField.type === 'password') {
                passwordField.type = 'text';
                icon.classList.remove('fa-eye');
                icon.classList.add('fa-eye-slash');
            } else {
                passwordField.type = 'password';
                icon.classList.remove('fa-eye-slash');
                icon.classList.add('fa-eye');
            }
        });
    }
    
    // Form submission effects
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.style.transform = 'scale(0.95)';
                setTimeout(() => {
                    submitBtn.style.transform = 'scale(1)';
                }, 150);
            }
            
            // Show loading overlay
            const loadingOverlay = document.getElementById('loadingOverlay');
            if (loadingOverlay) {
                loadingOverlay.style.display = 'flex';
            }
        });
    });
}

function createInputRipple(input) {
    const ripple = document.createElement('div');
    ripple.style.position = 'absolute';
    ripple.style.borderRadius = '50%';
    ripple.style.background = 'rgba(0, 255, 255, 0.3)';
    ripple.style.transform = 'scale(0)';
    ripple.style.animation = 'ripple 0.6s linear';
    ripple.style.left = '50%';
    ripple.style.top = '50%';
    ripple.style.width = '20px';
    ripple.style.height = '20px';
    ripple.style.marginLeft = '-10px';
    ripple.style.marginTop = '-10px';
    ripple.style.pointerEvents = 'none';
    
    input.parentElement.style.position = 'relative';
    input.parentElement.appendChild(ripple);
    
    setTimeout(() => {
        ripple.remove();
    }, 600);
}

/* ========================================
   LOADING EFFECTS
   ======================================== */
function initLoadingEffects() {
    // Demo credentials functionality
    window.fillDemoCredentials = function() {
        const usernameField = document.getElementById('username');
        const passwordField = document.getElementById('password');
        
        if (usernameField && passwordField) {
            // Animate filling
            typeText(usernameField, 'demo@genefit.com', 50);
            setTimeout(() => {
                typeText(passwordField, 'demo123', 50);
            }, 1000);
            
            // Add glow effect
            [usernameField, passwordField].forEach(field => {
                field.style.boxShadow = '0 0 20px rgba(0, 255, 255, 0.5)';
                setTimeout(() => {
                    field.style.boxShadow = '';
                }, 2000);
            });
        }
    };
    
    // Hide loading overlay on page load
    window.addEventListener('load', function() {
        const loadingOverlay = document.getElementById('loadingOverlay');
        if (loadingOverlay) {
            setTimeout(() => {
                loadingOverlay.style.display = 'none';
            }, 1000);
        }
    });
}

function typeText(element, text, speed) {
    element.value = '';
    let i = 0;
    const timer = setInterval(() => {
        if (i < text.length) {
            element.value += text.charAt(i);
            i++;
        } else {
            clearInterval(timer);
        }
    }, speed);
}

/* ========================================
   NAVBAR EFFECTS
   ======================================== */
function initNavbarEffects() {
    const navbar = document.querySelector('.epic-navbar');
    if (!navbar) return;
    
    let lastScrollTop = 0;
    
    window.addEventListener('scroll', function() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        
        // Add scrolled class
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
    });
}

/* ========================================
   BUTTON EFFECTS
   ======================================== */
document.addEventListener('click', function(e) {
    if (e.target.classList.contains('epic-btn') || e.target.closest('.epic-btn')) {
        const btn = e.target.classList.contains('epic-btn') ? e.target : e.target.closest('.epic-btn');
        createButtonRipple(e, btn);
    }
});

function createButtonRipple(event, button) {
    const ripple = document.createElement('span');
    const rect = button.getBoundingClientRect();
    const size = Math.max(rect.width, rect.height);
    const x = event.clientX - rect.left - size / 2;
    const y = event.clientY - rect.top - size / 2;
    
    ripple.style.width = ripple.style.height = size + 'px';
    ripple.style.left = x + 'px';
    ripple.style.top = y + 'px';
    ripple.classList.add('ripple-effect');
    
    button.appendChild(ripple);
    
    setTimeout(() => {
        ripple.remove();
    }, 600);
}

/* ========================================
   MOUSE TRAIL EFFECT
   ======================================== */
let mouseTrail = [];
const trailLength = 20;

document.addEventListener('mousemove', function(e) {
    mouseTrail.push({
        x: e.clientX,
        y: e.clientY,
        time: Date.now()
    });
    
    if (mouseTrail.length > trailLength) {
        mouseTrail.shift();
    }
    
    updateMouseTrail();
});

function updateMouseTrail() {
    const existingTrails = document.querySelectorAll('.mouse-trail');
    existingTrails.forEach(trail => trail.remove());
    
    mouseTrail.forEach((point, index) => {
        const trail = document.createElement('div');
        trail.className = 'mouse-trail';
        trail.style.position = 'fixed';
        trail.style.left = point.x + 'px';
        trail.style.top = point.y + 'px';
        trail.style.width = '4px';
        trail.style.height = '4px';
        trail.style.background = `rgba(0, 255, 255, ${index / trailLength})`;
        trail.style.borderRadius = '50%';
        trail.style.pointerEvents = 'none';
        trail.style.zIndex = '9999';
        trail.style.transform = 'translate(-50%, -50%)';
        
        document.body.appendChild(trail);
        
        setTimeout(() => {
            trail.remove();
        }, 1000);
    });
}

/* ========================================
   KEYBOARD SHORTCUTS
   ======================================== */
document.addEventListener('keydown', function(e) {
    // Ctrl + Enter to submit forms
    if (e.ctrlKey && e.key === 'Enter') {
        const activeForm = document.querySelector('form');
        if (activeForm) {
            activeForm.submit();
        }
    }
    
    // Escape to close modals/overlays
    if (e.key === 'Escape') {
        const loadingOverlay = document.getElementById('loadingOverlay');
        if (loadingOverlay && loadingOverlay.style.display === 'flex') {
            loadingOverlay.style.display = 'none';
        }
    }
});

/* ========================================
   PERFORMANCE OPTIMIZATION
   ======================================== */
// Throttle scroll events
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

// Debounce resize events
function debounce(func, wait) {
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

/* ========================================
   CSS ANIMATIONS (Added via JavaScript)
   ======================================== */
const style = document.createElement('style');
style.textContent = `
    @keyframes ripple {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
    
    .ripple-effect {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.6);
        transform: scale(0);
        animation: ripple 0.6s linear;
        pointer-events: none;
    }
    
    .focused .epic-input {
        transform: scale(1.02);
        box-shadow: 0 0 30px rgba(0, 255, 255, 0.4) !important;
    }
    
    .has-value .epic-label {
        color: var(--primary-neon) !important;
        text-shadow: 0 0 10px var(--primary-neon);
    }
    
    .mouse-trail {
        box-shadow: 0 0 10px currentColor;
    }
`;
document.head.appendChild(style);

/* ========================================
   EASTER EGGS
   ======================================== */
let konamiCode = [];
const konamiSequence = [
    'ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown',
    'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight',
    'KeyB', 'KeyA'
];

document.addEventListener('keydown', function(e) {
    konamiCode.push(e.code);
    
    if (konamiCode.length > konamiSequence.length) {
        konamiCode.shift();
    }
    
    if (konamiCode.join(',') === konamiSequence.join(',')) {
        activateEasterEgg();
        konamiCode = [];
    }
});

function activateEasterEgg() {
    // Create rainbow DNA animation
    const dnaLoaders = document.querySelectorAll('.dna-loader');
    dnaLoaders.forEach(loader => {
        loader.style.animation = 'dnaRotate 0.5s linear infinite, rainbow 2s linear infinite';
    });
    
    // Show secret message
    const message = document.createElement('div');
    message.innerHTML = '🧬 KONAMI CODE ACTIVATED! 🧬<br>You\'ve unlocked the secret GeneFit mode!';
    message.style.cssText = `
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        background: rgba(0, 0, 0, 0.9);
        color: #00ffff;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        z-index: 10000;
        font-family: 'Orbitron', monospace;
        border: 2px solid #00ffff;
        box-shadow: 0 0 30px #00ffff;
    `;
    
    document.body.appendChild(message);
    
    setTimeout(() => {
        message.remove();
    }, 3000);
    
    console.log('🎉 Easter egg activated! You found the secret GeneFit mode!');
}

// Add rainbow animation
const rainbowStyle = document.createElement('style');
rainbowStyle.textContent = `
    @keyframes rainbow {
        0% { filter: hue-rotate(0deg); }
        100% { filter: hue-rotate(360deg); }
    }
`;
document.head.appendChild(rainbowStyle);

/* ========================================
   MATRIX RAIN EFFECT
   ======================================== */
function initMatrixRain() {
    const matrixContainer = document.createElement('div');
    matrixContainer.className = 'matrix-rain';
    document.body.appendChild(matrixContainer);
    
    const characters = 'ATCG01010101ATCGATCGATCG';
    const columns = Math.floor(window.innerWidth / 20);
    
    for (let i = 0; i < columns; i++) {
        createMatrixColumn(matrixContainer, i * 20, characters);
    }
}

function createMatrixColumn(container, x, characters) {
    const column = document.createElement('div');
    column.className = 'matrix-column';
    column.style.left = x + 'px';
    column.style.animationDuration = (Math.random() * 3 + 2) + 's';
    column.style.animationDelay = Math.random() * 2 + 's';
    
    let text = '';
    for (let i = 0; i < 20; i++) {
        text += characters[Math.floor(Math.random() * characters.length)] + '<br>';
    }
    column.innerHTML = text;
    
    container.appendChild(column);
    
    // Recreate column after animation
    setTimeout(() => {
        if (column.parentNode) {
            column.remove();
            createMatrixColumn(container, x, characters);
        }
    }, (Math.random() * 3 + 2) * 1000);
}

/* ========================================
   CYBER GRID EFFECT
   ======================================== */
function initCyberGrid() {
    const grid = document.createElement('div');
    grid.className = 'cyber-grid';
    document.body.appendChild(grid);
}

/* ========================================
   ENERGY ORBS EFFECT
   ======================================== */
function initEnergyOrbs() {
    const orbContainer = document.createElement('div');
    orbContainer.style.position = 'fixed';
    orbContainer.style.top = '0';
    orbContainer.style.left = '0';
    orbContainer.style.width = '100%';
    orbContainer.style.height = '100%';
    orbContainer.style.pointerEvents = 'none';
    orbContainer.style.zIndex = '-1';
    document.body.appendChild(orbContainer);
    
    for (let i = 0; i < 3; i++) {
        const orb = document.createElement('div');
        orb.className = 'energy-orb';
        orb.style.left = Math.random() * window.innerWidth + 'px';
        orb.style.top = Math.random() * window.innerHeight + 'px';
        orbContainer.appendChild(orb);
    }
}

/* ========================================
   EPIC CURSOR TRAIL
   ======================================== */
let cursorTrail = [];
const trailLength = 10;

document.addEventListener('mousemove', function(e) {
    cursorTrail.push({
        x: e.clientX,
        y: e.clientY,
        time: Date.now()
    });
    
    if (cursorTrail.length > trailLength) {
        cursorTrail.shift();
    }
    
    updateCursorTrail();
});

function updateCursorTrail() {
    const existingTrails = document.querySelectorAll('.cursor-trail');
    existingTrails.forEach(trail => trail.remove());
    
    cursorTrail.forEach((point, index) => {
        const trail = document.createElement('div');
        trail.className = 'cursor-trail';
        trail.style.position = 'fixed';
        trail.style.left = point.x + 'px';
        trail.style.top = point.y + 'px';
        trail.style.width = '6px';
        trail.style.height = '6px';
        trail.style.background = `rgba(0, 255, 255, ${index / trailLength})`;
        trail.style.borderRadius = '50%';
        trail.style.pointerEvents = 'none';
        trail.style.zIndex = '9999';
        trail.style.transform = 'translate(-50%, -50%)';
        trail.style.boxShadow = `0 0 10px rgba(0, 255, 255, ${index / trailLength})`;
        
        document.body.appendChild(trail);
        
        setTimeout(() => {
            trail.remove();
        }, 500);
    });
}

/* ========================================
   EPIC SOUND EFFECTS (Optional)
   ======================================== */
function playEpicSound(type) {
    // Create audio context for sound effects
    if (typeof AudioContext !== 'undefined' || typeof webkitAudioContext !== 'undefined') {
        const audioContext = new (AudioContext || webkitAudioContext)();
        
        const oscillator = audioContext.createOscillator();
        const gainNode = audioContext.createGain();
        
        oscillator.connect(gainNode);
        gainNode.connect(audioContext.destination);
        
        switch(type) {
            case 'hover':
                oscillator.frequency.setValueAtTime(800, audioContext.currentTime);
                gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
                gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
                break;
            case 'click':
                oscillator.frequency.setValueAtTime(1200, audioContext.currentTime);
                gainNode.gain.setValueAtTime(0.2, audioContext.currentTime);
                gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.2);
                break;
        }
        
        oscillator.start(audioContext.currentTime);
        oscillator.stop(audioContext.currentTime + 0.2);
    }
}

/* ========================================
   EPIC PERFORMANCE MONITOR
   ======================================== */
function initPerformanceMonitor() {
    let frameCount = 0;
    let lastTime = performance.now();
    
    function updateFPS() {
        frameCount++;
        const currentTime = performance.now();
        
        if (currentTime - lastTime >= 1000) {
            const fps = Math.round((frameCount * 1000) / (currentTime - lastTime));
            console.log(`🚀 GeneFit FPS: ${fps}`);
            frameCount = 0;
            lastTime = currentTime;
        }
        
        requestAnimationFrame(updateFPS);
    }
    
    requestAnimationFrame(updateFPS);
}

// Initialize performance monitor in development
if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
    initPerformanceMonitor();
}