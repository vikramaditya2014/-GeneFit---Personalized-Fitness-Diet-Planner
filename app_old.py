from flask import Flask, render_template, request, jsonify, session, redirect
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Genomic traits database (simplified for demo)
GENETIC_TRAITS = {
    'lactose_intolerance': {
        'name': 'Lactose Intolerance',
        'description': 'Ability to digest lactose in dairy products',
        'variants': {
            'CC': {'risk': 'Low', 'recommendation': 'Can consume dairy products normally'},
            'CT': {'risk': 'Medium', 'recommendation': 'May experience mild discomfort with large amounts of dairy'},
            'TT': {'risk': 'High', 'recommendation': 'Avoid dairy or use lactose-free alternatives'}
        }
    },
    'caffeine_sensitivity': {
        'name': 'Caffeine Sensitivity',
        'description': 'How quickly your body metabolizes caffeine',
        'variants': {
            'AA': {'risk': 'Fast', 'recommendation': 'Can consume caffeine normally, up to 400mg/day'},
            'AC': {'risk': 'Medium', 'recommendation': 'Moderate caffeine intake, limit to 200mg/day'},
            'CC': {'risk': 'Slow', 'recommendation': 'Limit caffeine intake, avoid after 2 PM'}
        }
    },
    'vitamin_d_deficiency': {
        'name': 'Vitamin D Deficiency Risk',
        'description': 'Genetic predisposition to vitamin D deficiency',
        'variants': {
            'GG': {'risk': 'Low', 'recommendation': 'Normal vitamin D requirements'},
            'GT': {'risk': 'Medium', 'recommendation': 'Consider vitamin D supplementation'},
            'TT': {'risk': 'High', 'recommendation': 'Regular vitamin D testing and supplementation recommended'}
        }
    },
    'alcohol_metabolism': {
        'name': 'Alcohol Metabolism',
        'description': 'How efficiently your body processes alcohol',
        'variants': {
            'GG': {'risk': 'Fast', 'recommendation': 'Normal alcohol tolerance'},
            'GA': {'risk': 'Medium', 'recommendation': 'Moderate alcohol consumption recommended'},
            'AA': {'risk': 'Slow', 'recommendation': 'Limit alcohol intake, increased health risks'}
        }
    },
    'carb_sensitivity': {
        'name': 'Carbohydrate Sensitivity',
        'description': 'How your body responds to carbohydrates',
        'variants': {
            'CC': {'risk': 'Low', 'recommendation': 'Can handle higher carb diets well'},
            'CT': {'risk': 'Medium', 'recommendation': 'Moderate carbohydrate intake recommended'},
            'TT': {'risk': 'High', 'recommendation': 'Low-carb diet may be beneficial'}
        }
    }
}

# Fitness recommendations based on genetic traits
FITNESS_RECOMMENDATIONS = {
    'endurance_focused': {
        'name': 'Endurance Training',
        'exercises': ['Running', 'Cycling', 'Swimming', 'Rowing'],
        'duration': '45-60 minutes',
        'frequency': '4-5 times per week'
    },
    'strength_focused': {
        'name': 'Strength Training',
        'exercises': ['Weight lifting', 'Resistance training', 'Bodyweight exercises'],
        'duration': '30-45 minutes',
        'frequency': '3-4 times per week'
    },
    'mixed_training': {
        'name': 'Mixed Training',
        'exercises': ['HIIT', 'Circuit training', 'Yoga', 'Pilates'],
        'duration': '30-45 minutes',
        'frequency': '4-5 times per week'
    }
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/genetic-test')
def genetic_test():
    return render_template('genetic_test.html', traits=GENETIC_TRAITS)

@app.route('/submit-genetic-data', methods=['POST'])
def submit_genetic_data():
    genetic_data = request.json
    session['genetic_data'] = genetic_data
    
    # Generate personalized recommendations
    recommendations = generate_recommendations(genetic_data)
    session['recommendations'] = recommendations
    
    return jsonify({'success': True, 'recommendations': recommendations})

@app.route('/dashboard')
def dashboard():
    if 'genetic_data' not in session:
        return redirect('/')
    
    return render_template('dashboard.html', 
                         genetic_data=session.get('genetic_data'),
                         recommendations=session.get('recommendations'))

@app.route('/meal-plan')
def meal_plan():
    if 'recommendations' not in session:
        return redirect('/')
    
    meal_plan = generate_meal_plan(session.get('genetic_data'))
    return render_template('meal_plan.html', meal_plan=meal_plan)

@app.route('/fitness-plan')
def fitness_plan():
    if 'recommendations' not in session:
        return redirect('/')
    
    fitness_plan = generate_fitness_plan(session.get('genetic_data'))
    return render_template('fitness_plan.html', fitness_plan=fitness_plan)

def generate_recommendations(genetic_data):
    recommendations = {
        'diet': [],
        'fitness': [],
        'lifestyle': [],
        'supplements': []
    }
    
    for trait, variant in genetic_data.items():
        if trait in GENETIC_TRAITS:
            trait_info = GENETIC_TRAITS[trait]
            if variant in trait_info['variants']:
                recommendation = trait_info['variants'][variant]['recommendation']
                
                # Categorize recommendations
                if 'dairy' in recommendation.lower() or 'diet' in recommendation.lower():
                    recommendations['diet'].append({
                        'trait': trait_info['name'],
                        'recommendation': recommendation
                    })
                elif 'caffeine' in recommendation.lower():
                    recommendations['lifestyle'].append({
                        'trait': trait_info['name'],
                        'recommendation': recommendation
                    })
                elif 'vitamin' in recommendation.lower() or 'supplementation' in recommendation.lower():
                    recommendations['supplements'].append({
                        'trait': trait_info['name'],
                        'recommendation': recommendation
                    })
    
    return recommendations

def generate_meal_plan(genetic_data):
    # Simple meal plan generation based on genetic traits
    meal_plan = {
        'breakfast': [],
        'lunch': [],
        'dinner': [],
        'snacks': []
    }
    
    # Base meals
    base_meals = {
        'breakfast': ['Oatmeal with berries', 'Greek yogurt with nuts', 'Scrambled eggs with vegetables'],
        'lunch': ['Grilled chicken salad', 'Quinoa bowl with vegetables', 'Salmon with sweet potato'],
        'dinner': ['Lean protein with vegetables', 'Stir-fry with brown rice', 'Grilled fish with quinoa'],
        'snacks': ['Mixed nuts', 'Fresh fruit', 'Vegetable sticks with hummus']
    }
    
    # Modify based on genetic traits
    for trait, variant in genetic_data.items():
        if trait == 'lactose_intolerance' and variant in ['CT', 'TT']:
            # Replace dairy options
            base_meals['breakfast'] = [meal.replace('Greek yogurt', 'Almond yogurt') for meal in base_meals['breakfast']]
        elif trait == 'carb_sensitivity' and variant == 'TT':
            # Reduce carb options
            base_meals['lunch'] = [meal.replace('Quinoa bowl', 'Protein salad') for meal in base_meals['lunch']]
            base_meals['dinner'] = [meal.replace('brown rice', 'cauliflower rice') for meal in base_meals['dinner']]
    
    return base_meals

def generate_fitness_plan(genetic_data):
    # Default to mixed training
    fitness_type = 'mixed_training'
    
    # This is a simplified example - in reality, you'd have more complex logic
    # based on genetic variants related to muscle fiber types, recovery, etc.
    
    plan = FITNESS_RECOMMENDATIONS[fitness_type].copy()
    
    # Add weekly schedule
    plan['weekly_schedule'] = {
        'Monday': 'Strength Training - Upper Body',
        'Tuesday': 'Cardio - 30 min run',
        'Wednesday': 'Strength Training - Lower Body',
        'Thursday': 'HIIT Workout',
        'Friday': 'Yoga/Flexibility',
        'Saturday': 'Active Recovery - Walk',
        'Sunday': 'Rest Day'
    }
    
    return plan

if __name__ == '__main__':
    app.run(debug=True)