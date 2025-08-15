// Main JavaScript for GeneFit Application

// Global variables
let geneticData = {};
let userProgress = {
    weeklyWorkouts: 0,
    monthlyWorkouts: 0,
    completedMeals: 0
};

// Initialize application
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    loadUserProgress();
    setupEventListeners();
});

function initializeApp() {
    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });
    
    // Initialize tooltips if Bootstrap is available
    if (typeof bootstrap !== 'undefined') {
        var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
}

function setupEventListeners() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Add click handlers for interactive elements
    setupMealPlanInteractions();
    setupFitnessPlanInteractions();
    setupProgressTracking();
}

function setupMealPlanInteractions() {
    const mealItems = document.querySelectorAll('.meal-item');
    
    mealItems.forEach(item => {
        item.addEventListener('click', function() {
            this.classList.toggle('selected');
            updateMealSelection(this);
        });
        
        // Add hover effects
        item.addEventListener('mouseenter', function() {
            if (!this.classList.contains('selected')) {
                this.style.backgroundColor = '#f8f9fa';
                this.style.borderColor = '#007bff';
            }
        });
        
        item.addEventListener('mouseleave', function() {
            if (!this.classList.contains('selected')) {
                this.style.backgroundColor = '';
                this.style.borderColor = '#dee2e6';
            }
        });
    });
}

function setupFitnessPlanInteractions() {
    const exerciseCards = document.querySelectorAll('.exercise-card');
    
    exerciseCards.forEach(card => {
        card.addEventListener('click', function() {
            this.classList.toggle('selected');
            updateExerciseSelection(this);
        });
    });
}

function setupProgressTracking() {
    // Load progress from localStorage
    const savedProgress = localStorage.getItem('genefitProgress');
    if (savedProgress) {
        userProgress = JSON.parse(savedProgress);
        updateProgressDisplay();
    }
}

function updateMealSelection(mealElement) {
    const mealName = mealElement.querySelector('h6').textContent;
    
    if (mealElement.classList.contains('selected')) {
        mealElement.style.backgroundColor = '#e3f2fd';
        mealElement.style.borderColor = '#2196f3';
        
        // Add to selected meals
        if (!userProgress.selectedMeals) {
            userProgress.selectedMeals = [];
        }
        userProgress.selectedMeals.push(mealName);
        
        // Show success message
        showToast(`Added "${mealName}" to your meal plan!`, 'success');
    } else {
        mealElement.style.backgroundColor = '';
        mealElement.style.borderColor = '#dee2e6';
        
        // Remove from selected meals
        if (userProgress.selectedMeals) {
            userProgress.selectedMeals = userProgress.selectedMeals.filter(meal => meal !== mealName);
        }
    }
    
    saveUserProgress();
}

function updateExerciseSelection(exerciseElement) {
    const exerciseName = exerciseElement.querySelector('h6').textContent;
    
    if (exerciseElement.classList.contains('selected')) {
        exerciseElement.style.backgroundColor = '#e8f5e8';
        exerciseElement.style.borderColor = '#28a745';
        
        // Add to selected exercises
        if (!userProgress.selectedExercises) {
            userProgress.selectedExercises = [];
        }
        userProgress.selectedExercises.push(exerciseName);
        
        showToast(`Added "${exerciseName}" to your favorites!`, 'success');
    } else {
        exerciseElement.style.backgroundColor = '';
        exerciseElement.style.borderColor = '#dee2e6';
        
        // Remove from selected exercises
        if (userProgress.selectedExercises) {
            userProgress.selectedExercises = userProgress.selectedExercises.filter(ex => ex !== exerciseName);
        }
    }
    
    saveUserProgress();
}

function logWorkout() {
    userProgress.weeklyWorkouts++;
    userProgress.monthlyWorkouts++;
    
    updateProgressDisplay();
    saveUserProgress();
    
    showToast('Workout logged successfully!', 'success');
    
    // Check for achievements
    checkAchievements();
}

function updateProgressDisplay() {
    const weeklyProgress = document.getElementById('weeklyProgress');
    const monthlyProgress = document.getElementById('monthlyProgress');
    
    if (weeklyProgress) {
        const weeklyPercent = Math.min((userProgress.weeklyWorkouts / 5) * 100, 100);
        weeklyProgress.style.width = weeklyPercent + '%';
        weeklyProgress.textContent = `${userProgress.weeklyWorkouts}/5`;
    }
    
    if (monthlyProgress) {
        const monthlyPercent = Math.min((userProgress.monthlyWorkouts / 20) * 100, 100);
        monthlyProgress.style.width = monthlyPercent + '%';
        monthlyProgress.textContent = Math.round(monthlyPercent) + '%';
    }
}

function checkAchievements() {
    if (userProgress.weeklyWorkouts === 5) {
        showAchievement('Weekly Warrior!', 'You completed 5 workouts this week!');
        userProgress.weeklyWorkouts = 0; // Reset for next week
    }
    
    if (userProgress.monthlyWorkouts === 20) {
        showAchievement('Monthly Master!', 'You completed 20 workouts this month!');
    }
    
    if (userProgress.selectedMeals && userProgress.selectedMeals.length >= 10) {
        showAchievement('Meal Planner Pro!', 'You\'ve selected 10+ meals for your plan!');
    }
}

function showAchievement(title, message) {
    // Create achievement modal or notification
    const achievementHtml = `
        <div class="modal fade" id="achievementModal" tabindex="-1">
            <div class="modal-dialog modal-dialog-centered">
                <div class="modal-content">
                    <div class="modal-header bg-success text-white">
                        <h5 class="modal-title">
                            <i class="fas fa-trophy me-2"></i>${title}
                        </h5>
                        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
                    </div>
                    <div class="modal-body text-center">
                        <i class="fas fa-medal fa-4x text-warning mb-3"></i>
                        <p class="lead">${message}</p>
                        <p class="text-muted">Keep up the great work!</p>
                    </div>
                    <div class="modal-footer">
                        <button type="button" class="btn btn-success" data-bs-dismiss="modal">Awesome!</button>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    // Remove existing achievement modal
    const existingModal = document.getElementById('achievementModal');
    if (existingModal) {
        existingModal.remove();
    }
    
    // Add new modal to body
    document.body.insertAdjacentHTML('beforeend', achievementHtml);
    
    // Show modal
    const modal = new bootstrap.Modal(document.getElementById('achievementModal'));
    modal.show();
    
    // Remove modal after it's hidden
    document.getElementById('achievementModal').addEventListener('hidden.bs.modal', function() {
        this.remove();
    });
}

function showToast(message, type = 'info') {
    // Create toast notification
    const toastHtml = `
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert" style="position: fixed; top: 20px; right: 20px; z-index: 9999;">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', toastHtml);
    
    const toastElement = document.querySelector('.toast:last-child');
    const toast = new bootstrap.Toast(toastElement, { delay: 3000 });
    toast.show();
    
    // Remove toast after it's hidden
    toastElement.addEventListener('hidden.bs.toast', function() {
        this.remove();
    });
}

function saveUserProgress() {
    localStorage.setItem('genefitProgress', JSON.stringify(userProgress));
}

function loadUserProgress() {
    const savedProgress = localStorage.getItem('genefitProgress');
    if (savedProgress) {
        userProgress = JSON.parse(savedProgress);
    }
}

// Genetic test simulation
function simulateGeneticTest() {
    const traits = ['lactose_intolerance', 'caffeine_sensitivity', 'vitamin_d_deficiency', 'alcohol_metabolism', 'carb_sensitivity'];
    const variants = {
        'lactose_intolerance': ['CC', 'CT', 'TT'],
        'caffeine_sensitivity': ['AA', 'AC', 'CC'],
        'vitamin_d_deficiency': ['GG', 'GT', 'TT'],
        'alcohol_metabolism': ['GG', 'GA', 'AA'],
        'carb_sensitivity': ['CC', 'CT', 'TT']
    };
    
    traits.forEach(trait => {
        const traitVariants = variants[trait];
        const randomVariant = traitVariants[Math.floor(Math.random() * traitVariants.length)];
        const radioButton = document.querySelector(`input[name="${trait}"][value="${randomVariant}"]`);
        if (radioButton) {
            radioButton.checked = true;
        }
    });
    
    // Add visual feedback
    const form = document.getElementById('geneticForm');
    if (form) {
        form.style.opacity = '0.7';
        setTimeout(() => {
            form.style.opacity = '1';
            showToast('Genetic test simulation complete! Review your results and generate your plan.', 'success');
        }, 1000);
    }
}

// Export functions for global use
window.simulateGeneticTest = simulateGeneticTest;
window.logWorkout = logWorkout;
window.updateProgress = logWorkout; // Alias for backward compatibility

// Utility functions
function formatDate(date) {
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    }).format(date);
}

function calculateBMI(weight, height) {
    // weight in kg, height in cm
    const heightInMeters = height / 100;
    return (weight / (heightInMeters * heightInMeters)).toFixed(1);
}

function getBMICategory(bmi) {
    if (bmi < 18.5) return 'Underweight';
    if (bmi < 25) return 'Normal weight';
    if (bmi < 30) return 'Overweight';
    return 'Obese';
}

// Performance monitoring
function trackPageLoad() {
    window.addEventListener('load', function() {
        const loadTime = performance.now();
        console.log(`Page loaded in ${loadTime.toFixed(2)}ms`);
        
        // Track to analytics if available
        if (typeof gtag !== 'undefined') {
            gtag('event', 'page_load_time', {
                'value': Math.round(loadTime)
            });
        }
    });
}

// Initialize performance tracking
trackPageLoad();