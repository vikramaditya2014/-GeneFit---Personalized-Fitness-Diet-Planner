from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, TextAreaField, IntegerField, BooleanField
from wtforms.validators import DataRequired, Length, EqualTo, NumberRange
import re

# Custom email validator
def email_validator(form, field):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, field.data):
        raise ValueError('Invalid email address')
from werkzeug.security import generate_password_hash, check_password_hash
import json
import os
from datetime import datetime, timedelta
import secrets

app = Flask(__name__)

# Configuration - Cloud-ready
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', secrets.token_hex(16))
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///geneFit.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Session configuration for cloud deployment
app.config['SESSION_COOKIE_SECURE'] = os.environ.get('FLASK_ENV') == 'production'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

# Initialize extensions
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

# User Model
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    height = db.Column(db.Float)  # in cm
    weight = db.Column(db.Float)  # in kg
    activity_level = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    genetic_profiles = db.relationship('GeneticProfile', backref='user', lazy=True, cascade='all, delete-orphan')
    meal_plans = db.relationship('MealPlan', backref='user', lazy=True, cascade='all, delete-orphan')
    fitness_logs = db.relationship('FitnessLog', backref='user', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def get_bmi(self):
        if self.height and self.weight:
            height_m = self.height / 100
            return round(self.weight / (height_m ** 2), 1)
        return None

    def get_bmi_category(self):
        bmi = self.get_bmi()
        if not bmi:
            return "Unknown"
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

# Genetic Profile Model
class GeneticProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    trait_name = db.Column(db.String(100), nullable=False)
    variant = db.Column(db.String(10), nullable=False)
    risk_level = db.Column(db.String(20))
    recommendation = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Meal Plan Model
class MealPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    meal_type = db.Column(db.String(20), nullable=False)  # breakfast, lunch, dinner, snack
    meal_name = db.Column(db.String(200), nullable=False)
    calories = db.Column(db.Integer)
    is_favorite = db.Column(db.Boolean, default=False)
    date_planned = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Fitness Log Model
class FitnessLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    exercise_name = db.Column(db.String(200), nullable=False)
    duration = db.Column(db.Integer)  # in minutes
    calories_burned = db.Column(db.Integer)
    workout_date = db.Column(db.Date, default=datetime.utcnow().date)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Database initialization
def init_db():
    """Initialize database tables"""
    try:
        db.create_all()
        print("Database tables created successfully!")
    except Exception as e:
        print(f"Error creating database tables: {e}")

# Error handlers for better cloud deployment
@app.errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500

# Forms
class RegistrationForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(min=2, max=50)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(min=2, max=50)])
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=20)])
    email = StringField('Email', validators=[DataRequired(), email_validator])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', 
                                   validators=[DataRequired(), EqualTo('password')])
    age = IntegerField('Age', validators=[NumberRange(min=13, max=120)])
    gender = SelectField('Gender', choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')])
    height = IntegerField('Height (cm)', validators=[NumberRange(min=100, max=250)])
    weight = IntegerField('Weight (kg)', validators=[NumberRange(min=30, max=300)])
    activity_level = SelectField('Activity Level', choices=[
        ('sedentary', 'Sedentary (little/no exercise)'),
        ('light', 'Lightly active (light exercise 1-3 days/week)'),
        ('moderate', 'Moderately active (moderate exercise 3-5 days/week)'),
        ('very', 'Very active (hard exercise 6-7 days/week)'),
        ('extra', 'Extra active (very hard exercise, physical job)')
    ])

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), email_validator])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')

class ProfileForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(min=2, max=50)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField('Email', validators=[DataRequired(), email_validator])
    age = IntegerField('Age', validators=[NumberRange(min=13, max=120)])
    gender = SelectField('Gender', choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')])
    height = IntegerField('Height (cm)', validators=[NumberRange(min=100, max=250)])
    weight = IntegerField('Weight (kg)', validators=[NumberRange(min=30, max=300)])
    activity_level = SelectField('Activity Level', choices=[
        ('sedentary', 'Sedentary (little/no exercise)'),
        ('light', 'Lightly active (light exercise 1-3 days/week)'),
        ('moderate', 'Moderately active (moderate exercise 3-5 days/week)'),
        ('very', 'Very active (hard exercise 6-7 days/week)'),
        ('extra', 'Extra active (very hard exercise, physical job)')
    ])

# Enhanced Genetic traits database
GENETIC_TRAITS = {
    'lactose_intolerance': {
        'name': 'Lactose Intolerance',
        'description': 'Ability to digest lactose in dairy products',
        'category': 'Nutrition',
        'variants': {
            'CC': {
                'risk': 'Low', 
                'recommendation': 'Can consume dairy products normally',
                'meal_impact': 'Include dairy products freely',
                'supplements': []
            },
            'CT': {
                'risk': 'Medium', 
                'recommendation': 'May experience mild discomfort with large amounts of dairy',
                'meal_impact': 'Limit dairy to small portions, prefer aged cheeses',
                'supplements': ['Lactase enzyme']
            },
            'TT': {
                'risk': 'High', 
                'recommendation': 'Avoid dairy or use lactose-free alternatives',
                'meal_impact': 'Use plant-based milk alternatives, lactose-free products',
                'supplements': ['Calcium', 'Vitamin D']
            }
        }
    },
    'caffeine_sensitivity': {
        'name': 'Caffeine Sensitivity',
        'description': 'How quickly your body metabolizes caffeine',
        'category': 'Metabolism',
        'variants': {
            'AA': {
                'risk': 'Fast', 
                'recommendation': 'Can consume caffeine normally, up to 400mg/day',
                'meal_impact': 'Coffee and tea can be consumed throughout the day',
                'supplements': []
            },
            'AC': {
                'risk': 'Medium', 
                'recommendation': 'Moderate caffeine intake, limit to 200mg/day',
                'meal_impact': 'Limit to 1-2 cups of coffee per day, avoid late afternoon',
                'supplements': []
            },
            'CC': {
                'risk': 'Slow', 
                'recommendation': 'Limit caffeine intake, avoid after 2 PM',
                'meal_impact': 'Prefer decaf options, green tea over coffee',
                'supplements': ['L-theanine for anxiety reduction']
            }
        }
    },
    'vitamin_d_deficiency': {
        'name': 'Vitamin D Deficiency Risk',
        'description': 'Genetic predisposition to vitamin D deficiency',
        'category': 'Vitamins',
        'variants': {
            'GG': {
                'risk': 'Low', 
                'recommendation': 'Normal vitamin D requirements',
                'meal_impact': 'Include fatty fish, egg yolks regularly',
                'supplements': []
            },
            'GT': {
                'risk': 'Medium', 
                'recommendation': 'Consider vitamin D supplementation',
                'meal_impact': 'Emphasize vitamin D rich foods, fortified products',
                'supplements': ['Vitamin D3 1000-2000 IU']
            },
            'TT': {
                'risk': 'High', 
                'recommendation': 'Regular vitamin D testing and supplementation recommended',
                'meal_impact': 'Prioritize vitamin D fortified foods, fatty fish',
                'supplements': ['Vitamin D3 2000-4000 IU', 'Regular blood testing']
            }
        }
    },
    'alcohol_metabolism': {
        'name': 'Alcohol Metabolism',
        'description': 'How efficiently your body processes alcohol',
        'category': 'Metabolism',
        'variants': {
            'GG': {
                'risk': 'Fast', 
                'recommendation': 'Normal alcohol tolerance',
                'meal_impact': 'Moderate alcohol consumption acceptable',
                'supplements': []
            },
            'GA': {
                'risk': 'Medium', 
                'recommendation': 'Moderate alcohol consumption recommended',
                'meal_impact': 'Limit to 1 drink per day, avoid binge drinking',
                'supplements': ['B-complex vitamins']
            },
            'AA': {
                'risk': 'Slow', 
                'recommendation': 'Limit alcohol intake, increased health risks',
                'meal_impact': 'Minimize alcohol, prefer non-alcoholic alternatives',
                'supplements': ['Milk thistle', 'NAC (N-acetylcysteine)']
            }
        }
    },
    'carb_sensitivity': {
        'name': 'Carbohydrate Sensitivity',
        'description': 'How your body responds to carbohydrates',
        'category': 'Metabolism',
        'variants': {
            'CC': {
                'risk': 'Low', 
                'recommendation': 'Can handle higher carb diets well',
                'meal_impact': 'Include whole grains, fruits freely',
                'supplements': []
            },
            'CT': {
                'risk': 'Medium', 
                'recommendation': 'Moderate carbohydrate intake recommended',
                'meal_impact': 'Focus on complex carbs, limit simple sugars',
                'supplements': ['Chromium picolinate']
            },
            'TT': {
                'risk': 'High', 
                'recommendation': 'Low-carb diet may be beneficial',
                'meal_impact': 'Emphasize proteins and healthy fats, limit carbs to <100g/day',
                'supplements': ['Berberine', 'Alpha-lipoic acid']
            }
        }
    },
    'fat_metabolism': {
        'name': 'Fat Metabolism',
        'description': 'How efficiently your body processes dietary fats',
        'category': 'Metabolism',
        'variants': {
            'AA': {
                'risk': 'Efficient', 
                'recommendation': 'Can handle higher fat diets well',
                'meal_impact': 'Include healthy fats like avocados, nuts, olive oil',
                'supplements': []
            },
            'AG': {
                'risk': 'Medium', 
                'recommendation': 'Moderate fat intake recommended',
                'meal_impact': 'Focus on omega-3 rich fats, limit saturated fats',
                'supplements': ['Omega-3 fish oil']
            },
            'GG': {
                'risk': 'Poor', 
                'recommendation': 'Lower fat diet may be beneficial',
                'meal_impact': 'Limit total fat to 20-25% of calories, avoid fried foods',
                'supplements': ['Lipase enzymes', 'Lecithin']
            }
        }
    },
    'exercise_response': {
        'name': 'Exercise Response',
        'description': 'Genetic predisposition to different types of exercise',
        'category': 'Fitness',
        'variants': {
            'II': {
                'risk': 'Power', 
                'recommendation': 'Better suited for high-intensity, short-duration activities',
                'meal_impact': 'Higher protein needs, creatine-rich foods',
                'supplements': ['Creatine monohydrate', 'Beta-alanine']
            },
            'ID': {
                'risk': 'Mixed', 
                'recommendation': 'Good for both endurance and power activities',
                'meal_impact': 'Balanced macronutrients, varied nutrition timing',
                'supplements': ['Whey protein', 'BCAAs']
            },
            'DD': {
                'risk': 'Endurance', 
                'recommendation': 'Better suited for endurance and aerobic activities',
                'meal_impact': 'Higher carbohydrate needs, focus on sustained energy',
                'supplements': ['Electrolytes', 'Iron (if deficient)']
            }
        }
    },
    'muscle_fiber_type': {
        'name': 'Muscle Fiber Composition',
        'description': 'Predominant muscle fiber type affecting training response',
        'category': 'Fitness',
        'variants': {
            'RR': {
                'risk': 'Fast-twitch', 
                'recommendation': 'Excel at explosive, high-intensity movements',
                'meal_impact': 'Higher protein needs, quick-digesting carbs post-workout',
                'supplements': ['Creatine', 'HMB']
            },
            'RX': {
                'risk': 'Mixed', 
                'recommendation': 'Balanced fiber type, versatile training response',
                'meal_impact': 'Balanced nutrition, adapt based on training phase',
                'supplements': ['Whey protein', 'Multivitamin']
            },
            'XX': {
                'risk': 'Slow-twitch', 
                'recommendation': 'Excel at endurance activities and sustained efforts',
                'meal_impact': 'Steady carbohydrate intake, emphasis on recovery nutrition',
                'supplements': ['Electrolytes', 'Magnesium']
            }
        }
    }
}

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        try:
            # Check if username or email already exists
            existing_user = User.query.filter(
                (User.username == form.username.data) | (User.email == form.email.data)
            ).first()
            
            if existing_user:
                if existing_user.username == form.username.data:
                    flash('Username already exists. Please choose a different one.', 'danger')
                else:
                    flash('Email already exists. Please use a different email.', 'danger')
                return render_template('register.html', form=form)
            
            # Create new user
            user = User(
                username=form.username.data,
                email=form.email.data,
                first_name=form.first_name.data,
                last_name=form.last_name.data,
                age=form.age.data,
                gender=form.gender.data,
                height=form.height.data,
                weight=form.weight.data,
                activity_level=form.activity_level.data
            )
            user.set_password(form.password.data)
            
            db.session.add(user)
            db.session.commit()
            
            flash('Registration successful! Welcome to GeneFit!', 'success')
            return redirect(url_for('login'))
            
        except Exception as e:
            db.session.rollback()
            flash('An error occurred during registration. Please try again.', 'danger')
            print(f"Registration error: {e}")
    
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        try:
            # Find user by email
            user = User.query.filter_by(email=form.email.data).first()
            
            if user and user.check_password(form.password.data):
                login_user(user, remember=form.remember_me.data)
                next_page = request.args.get('next')
                
                # Security check for next_page
                if next_page and not next_page.startswith('/'):
                    next_page = None
                    
                flash(f'Welcome back, {user.first_name}!', 'success')
                return redirect(next_page) if next_page else redirect(url_for('dashboard'))
            else:
                flash('Invalid email or password. Please try again.', 'danger')
                
        except Exception as e:
            flash('An error occurred during login. Please try again.', 'danger')
            print(f"Login error: {e}")
    
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileForm(obj=current_user)
    
    if form.validate_on_submit():
        # Check if email is already taken by another user
        existing_user = User.query.filter(
            (User.email == form.email.data) & (User.id != current_user.id)
        ).first()
        
        if existing_user:
            flash('Email already exists. Please choose a different one.', 'danger')
            return render_template('profile.html', form=form)
        
        # Update user profile
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        current_user.email = form.email.data
        current_user.age = form.age.data
        current_user.gender = form.gender.data
        current_user.height = form.height.data
        current_user.weight = form.weight.data
        current_user.activity_level = form.activity_level.data
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile'))
    
    return render_template('profile.html', form=form)

@app.route('/genetic-test')
@login_required
def genetic_test():
    # Get existing genetic profile
    existing_profile = {}
    for profile in current_user.genetic_profiles:
        existing_profile[profile.trait_name] = profile.variant
    
    return render_template('genetic_test.html', traits=GENETIC_TRAITS, existing_profile=existing_profile)

@app.route('/submit-genetic-data', methods=['POST'])
@login_required
def submit_genetic_data():
    genetic_data = request.json
    
    # Clear existing genetic profile
    GeneticProfile.query.filter_by(user_id=current_user.id).delete()
    
    # Save new genetic profile
    for trait, variant in genetic_data.items():
        if trait in GENETIC_TRAITS:
            trait_info = GENETIC_TRAITS[trait]
            if variant in trait_info['variants']:
                profile = GeneticProfile(
                    user_id=current_user.id,
                    trait_name=trait,
                    variant=variant,
                    risk_level=trait_info['variants'][variant]['risk'],
                    recommendation=trait_info['variants'][variant]['recommendation']
                )
                db.session.add(profile)
    
    db.session.commit()
    
    # Generate personalized recommendations
    recommendations = generate_recommendations(current_user)
    
    return jsonify({'success': True, 'recommendations': recommendations})

@app.route('/dashboard')
@login_required
def dashboard():
    # Get user's genetic profile
    genetic_profiles = current_user.genetic_profiles
    genetic_data = {profile.trait_name: profile.variant for profile in genetic_profiles}
    
    # Generate recommendations
    recommendations = generate_recommendations(current_user)
    
    # Get recent fitness logs
    recent_workouts = FitnessLog.query.filter_by(user_id=current_user.id)\
                                     .order_by(FitnessLog.workout_date.desc())\
                                     .limit(5).all()
    
    # Calculate weekly progress
    week_start = datetime.now().date() - timedelta(days=datetime.now().weekday())
    weekly_workouts = FitnessLog.query.filter(
        FitnessLog.user_id == current_user.id,
        FitnessLog.workout_date >= week_start
    ).count()
    
    return render_template('dashboard.html', 
                         genetic_data=genetic_data,
                         recommendations=recommendations,
                         recent_workouts=recent_workouts,
                         weekly_workouts=weekly_workouts,
                         user=current_user)

@app.route('/meal-plan')
@login_required
def meal_plan():
    # Get user's genetic profile
    genetic_profiles = {profile.trait_name: profile.variant for profile in current_user.genetic_profiles}
    
    # Generate personalized meal plan
    meal_plan = generate_meal_plan(genetic_profiles, current_user)
    
    # Get user's favorite meals
    favorite_meals = MealPlan.query.filter_by(user_id=current_user.id, is_favorite=True).all()
    
    return render_template('meal_plan.html', meal_plan=meal_plan, favorite_meals=favorite_meals)

@app.route('/fitness-plan')
@login_required
def fitness_plan():
    # Get user's genetic profile
    genetic_profiles = {profile.trait_name: profile.variant for profile in current_user.genetic_profiles}
    
    # Generate personalized fitness plan
    fitness_plan = generate_fitness_plan(genetic_profiles, current_user)
    
    # Get recent workouts
    recent_workouts = FitnessLog.query.filter_by(user_id=current_user.id)\
                                     .order_by(FitnessLog.workout_date.desc())\
                                     .limit(10).all()
    
    return render_template('fitness_plan.html', fitness_plan=fitness_plan, recent_workouts=recent_workouts)

@app.route('/log-workout', methods=['POST'])
@login_required
def log_workout():
    data = request.json
    
    workout = FitnessLog(
        user_id=current_user.id,
        exercise_name=data.get('exercise_name'),
        duration=data.get('duration'),
        calories_burned=data.get('calories_burned'),
        notes=data.get('notes', '')
    )
    
    db.session.add(workout)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Workout logged successfully!'})

@app.route('/save-meal', methods=['POST'])
@login_required
def save_meal():
    data = request.json
    
    meal = MealPlan(
        user_id=current_user.id,
        meal_type=data.get('meal_type'),
        meal_name=data.get('meal_name'),
        calories=data.get('calories'),
        is_favorite=data.get('is_favorite', False)
    )
    
    db.session.add(meal)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Meal saved successfully!'})

def generate_recommendations(user):
    """Generate comprehensive personalized recommendations based on genetic profile and user data"""
    recommendations = {
        'nutrition': [],
        'fitness': [],
        'lifestyle': [],
        'supplements': [],
        'meal_modifications': [],
        'workout_preferences': []
    }
    
    # Process genetic profiles
    genetic_data = {}
    for profile in user.genetic_profiles:
        genetic_data[profile.trait_name] = profile.variant
    
    # Generate nutrition recommendations
    for profile in user.genetic_profiles:
        trait_info = GENETIC_TRAITS.get(profile.trait_name, {})
        variant_info = trait_info.get('variants', {}).get(profile.variant, {})
        
        if trait_info.get('category') in ['Nutrition', 'Metabolism']:
            recommendations['nutrition'].append({
                'trait': trait_info.get('name', profile.trait_name),
                'recommendation': variant_info.get('recommendation', ''),
                'meal_impact': variant_info.get('meal_impact', ''),
                'risk_level': profile.risk_level,
                'priority': 'High' if profile.risk_level in ['High', 'Slow', 'Poor'] else 'Medium'
            })
            
            # Add meal modifications
            if variant_info.get('meal_impact'):
                recommendations['meal_modifications'].append({
                    'trait': trait_info.get('name'),
                    'modification': variant_info.get('meal_impact'),
                    'reason': variant_info.get('recommendation')
                })
        
        # Generate fitness recommendations
        elif trait_info.get('category') == 'Fitness':
            recommendations['fitness'].append({
                'trait': trait_info.get('name'),
                'recommendation': variant_info.get('recommendation', ''),
                'meal_impact': variant_info.get('meal_impact', ''),
                'risk_level': profile.risk_level
            })
            
            # Add workout preferences
            recommendations['workout_preferences'].append({
                'trait': trait_info.get('name'),
                'preference': variant_info.get('recommendation'),
                'nutrition_needs': variant_info.get('meal_impact')
            })
        
        # Generate supplement recommendations
        supplements = variant_info.get('supplements', [])
        if supplements:
            for supplement in supplements:
                recommendations['supplements'].append({
                    'supplement': supplement,
                    'reason': f"Based on {trait_info.get('name')} ({profile.variant})",
                    'trait': trait_info.get('name'),
                    'priority': 'High' if profile.risk_level in ['High', 'Slow', 'Poor'] else 'Medium'
                })
    
    # Add lifestyle recommendations based on user profile
    bmi = calculate_bmi(user.weight, user.height) if user.weight and user.height else None
    
    if user.activity_level == 'sedentary':
        recommendations['lifestyle'].append({
            'trait': 'Activity Level',
            'recommendation': 'Gradually increase daily movement with walking, stretching, and light activities',
            'risk_level': 'Medium',
            'priority': 'High'
        })
    elif user.activity_level in ['very', 'extra']:
        recommendations['lifestyle'].append({
            'trait': 'Activity Level',
            'recommendation': 'Focus on recovery, sleep quality, and injury prevention strategies',
            'risk_level': 'Low',
            'priority': 'Medium'
        })
    
    # Add age-specific recommendations
    if user.age:
        if user.age > 50:
            recommendations['lifestyle'].append({
                'trait': 'Age Factor',
                'recommendation': 'Emphasize bone health, balance training, and joint mobility',
                'risk_level': 'Medium',
                'priority': 'High'
            })
            recommendations['supplements'].append({
                'supplement': 'Calcium + Vitamin D',
                'reason': 'Age-related bone health support',
                'trait': 'Age Factor',
                'priority': 'High'
            })
        elif user.age < 25:
            recommendations['lifestyle'].append({
                'trait': 'Age Factor',
                'recommendation': 'Focus on building healthy habits and peak physical development',
                'risk_level': 'Low',
                'priority': 'Medium'
            })
    
    # Add BMI-based recommendations
    if bmi:
        if bmi < 18.5:
            recommendations['nutrition'].append({
                'trait': 'Body Composition',
                'recommendation': 'Focus on healthy weight gain with nutrient-dense foods',
                'meal_impact': 'Increase caloric intake with healthy fats and proteins',
                'risk_level': 'Medium',
                'priority': 'High'
            })
        elif bmi > 25:
            recommendations['nutrition'].append({
                'trait': 'Body Composition',
                'recommendation': 'Focus on sustainable weight management through balanced nutrition',
                'meal_impact': 'Emphasize portion control and nutrient density',
                'risk_level': 'Medium',
                'priority': 'High'
            })
    
    return recommendations

def calculate_bmi(weight, height):
    """Calculate BMI from weight (kg) and height (cm)"""
    if not weight or not height:
        return None
    height_m = height / 100  # Convert cm to meters
    return round(weight / (height_m ** 2), 1)

def generate_meal_plan(genetic_data, user):
    """Generate comprehensive personalized meal plan based on genetic profile and user data"""
    
    # Calculate daily caloric needs
    bmr = calculate_bmr(user)
    daily_calories = calculate_daily_calories(bmr, user.activity_level)
    
    # Base meal templates organized by dietary preferences
    meal_templates = {
        'high_protein': {
            'breakfast': [
                'Scrambled eggs with spinach and avocado',
                'Greek yogurt parfait with berries and nuts',
                'Protein smoothie with banana and almond butter',
                'Cottage cheese with sliced almonds and cinnamon'
            ],
            'lunch': [
                'Grilled chicken Caesar salad',
                'Salmon quinoa bowl with vegetables',
                'Turkey and avocado wrap with whole grain tortilla',
                'Lentil soup with side of mixed greens'
            ],
            'dinner': [
                'Baked cod with roasted vegetables',
                'Lean beef stir-fry with broccoli',
                'Grilled chicken with sweet potato',
                'Tofu curry with cauliflower rice'
            ],
            'snacks': [
                'Hard-boiled eggs',
                'Greek yogurt with berries',
                'Protein shake',
                'Mixed nuts and seeds'
            ]
        },
        'low_carb': {
            'breakfast': [
                'Avocado and egg bowl',
                'Chia seed pudding with coconut milk',
                'Vegetable omelet with cheese',
                'Smoked salmon with cream cheese'
            ],
            'lunch': [
                'Zucchini noodles with pesto chicken',
                'Cobb salad with grilled protein',
                'Lettuce wrap tacos with ground turkey',
                'Cauliflower soup with bacon bits'
            ],
            'dinner': [
                'Grilled steak with asparagus',
                'Baked salmon with green beans',
                'Chicken thighs with roasted Brussels sprouts',
                'Pork tenderloin with sautéed spinach'
            ],
            'snacks': [
                'Cheese and cucumber slices',
                'Avocado with sea salt',
                'Olives and nuts',
                'Celery with almond butter'
            ]
        },
        'balanced': {
            'breakfast': [
                'Oatmeal with berries and nuts',
                'Whole grain toast with avocado',
                'Smoothie bowl with granola',
                'Greek yogurt with honey and fruit'
            ],
            'lunch': [
                'Quinoa salad with grilled vegetables',
                'Brown rice bowl with tofu',
                'Whole grain sandwich with lean protein',
                'Mediterranean chickpea salad'
            ],
            'dinner': [
                'Grilled fish with quinoa and vegetables',
                'Chicken stir-fry with brown rice',
                'Lean beef with sweet potato',
                'Vegetarian pasta with marinara'
            ],
            'snacks': [
                'Apple with peanut butter',
                'Trail mix',
                'Hummus with vegetables',
                'Greek yogurt with granola'
            ]
        }
    }
    
    # Determine dietary approach based on genetics
    dietary_approach = 'balanced'  # default
    
    # Process genetic data to determine optimal diet
    genetic_profile = {}
    for trait, variant in genetic_data.items():
        genetic_profile[trait] = variant
    
    # Determine dietary approach based on genetic variants
    if genetic_profile.get('carb_sensitivity') == 'TT':
        dietary_approach = 'low_carb'
    elif genetic_profile.get('exercise_response') in ['II', 'ID'] or genetic_profile.get('muscle_fiber_type') == 'RR':
        dietary_approach = 'high_protein'
    
    # Select base meal plan
    base_meals = meal_templates[dietary_approach]
    
    # Create personalized meal plan
    meal_plan = {
        'dietary_approach': dietary_approach,
        'daily_calories': daily_calories,
        'macros': calculate_macros(daily_calories, dietary_approach, genetic_profile),
        'weekly_plan': {},
        'shopping_list': [],
        'meal_prep_tips': [],
        'genetic_modifications': []
    }
    
    # Generate 7-day meal plan
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    for i, day in enumerate(days):
        meal_plan['weekly_plan'][day] = {
            'breakfast': base_meals['breakfast'][i % len(base_meals['breakfast'])],
            'lunch': base_meals['lunch'][i % len(base_meals['lunch'])],
            'dinner': base_meals['dinner'][i % len(base_meals['dinner'])],
            'snacks': [base_meals['snacks'][i % len(base_meals['snacks'])]]
        }
    
    # Apply genetic modifications
    for trait, variant in genetic_profile.items():
        if trait in GENETIC_TRAITS:
            trait_info = GENETIC_TRAITS[trait]['variants'].get(variant, {})
            meal_impact = trait_info.get('meal_impact', '')
            
            if meal_impact:
                meal_plan['genetic_modifications'].append({
                    'trait': GENETIC_TRAITS[trait]['name'],
                    'modification': meal_impact,
                    'variant': variant
                })
                
                # Apply specific modifications
                if trait == 'lactose_intolerance' and variant in ['CT', 'TT']:
                    # Replace dairy in all meals
                    for day in meal_plan['weekly_plan']:
                        for meal_type in ['breakfast', 'lunch', 'dinner']:
                            meal = meal_plan['weekly_plan'][day][meal_type]
                            meal = meal.replace('Greek yogurt', 'coconut yogurt')
                            meal = meal.replace('milk', 'almond milk')
                            meal = meal.replace('cheese', 'nutritional yeast')
                            meal_plan['weekly_plan'][day][meal_type] = meal
                
                elif trait == 'caffeine_sensitivity' and variant == 'CC':
                    meal_plan['genetic_modifications'].append({
                        'trait': 'Caffeine Sensitivity',
                        'modification': 'Limit coffee to morning only, prefer herbal teas',
                        'variant': variant
                    })
    
    # Add activity-level adjustments
    if user.activity_level in ['very', 'extra']:
        meal_plan['meal_prep_tips'].extend([
            'Prepare post-workout protein shakes',
            'Pack extra snacks for training days',
            'Focus on recovery meals with anti-inflammatory foods'
        ])
        
        # Add extra snacks for high activity
        for day in meal_plan['weekly_plan']:
            meal_plan['weekly_plan'][day]['snacks'].append('Post-workout protein shake')
    
    elif user.activity_level == 'sedentary':
        meal_plan['meal_prep_tips'].extend([
            'Focus on portion control',
            'Emphasize nutrient-dense, lower-calorie foods',
            'Include metabolism-boosting spices and herbs'
        ])
    
    # Generate shopping list
    meal_plan['shopping_list'] = generate_shopping_list(meal_plan['weekly_plan'])
    
    return meal_plan

def calculate_bmr(user):
    """Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation"""
    if not all([user.weight, user.height, user.age]):
        return 2000  # Default value
    
    if user.gender == 'male':
        bmr = 10 * user.weight + 6.25 * user.height - 5 * user.age + 5
    else:
        bmr = 10 * user.weight + 6.25 * user.height - 5 * user.age - 161
    
    return round(bmr)

def calculate_daily_calories(bmr, activity_level):
    """Calculate daily caloric needs based on activity level"""
    activity_multipliers = {
        'sedentary': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'very': 1.725,
        'extra': 1.9
    }
    
    multiplier = activity_multipliers.get(activity_level, 1.55)
    return round(bmr * multiplier)

def calculate_macros(calories, dietary_approach, genetic_profile):
    """Calculate macronutrient distribution"""
    if dietary_approach == 'low_carb':
        return {
            'carbs': {'grams': round(calories * 0.15 / 4), 'percentage': 15},
            'protein': {'grams': round(calories * 0.35 / 4), 'percentage': 35},
            'fat': {'grams': round(calories * 0.50 / 9), 'percentage': 50}
        }
    elif dietary_approach == 'high_protein':
        return {
            'carbs': {'grams': round(calories * 0.35 / 4), 'percentage': 35},
            'protein': {'grams': round(calories * 0.35 / 4), 'percentage': 35},
            'fat': {'grams': round(calories * 0.30 / 9), 'percentage': 30}
        }
    else:  # balanced
        return {
            'carbs': {'grams': round(calories * 0.45 / 4), 'percentage': 45},
            'protein': {'grams': round(calories * 0.25 / 4), 'percentage': 25},
            'fat': {'grams': round(calories * 0.30 / 9), 'percentage': 30}
        }

def generate_shopping_list(weekly_plan):
    """Generate shopping list from weekly meal plan"""
    ingredients = set()
    
    # Common ingredients mapping
    ingredient_map = {
        'eggs': ['scrambled eggs', 'omelet', 'hard-boiled eggs'],
        'chicken': ['grilled chicken', 'chicken thighs', 'chicken stir-fry'],
        'salmon': ['baked salmon', 'smoked salmon', 'salmon quinoa'],
        'avocado': ['avocado', 'avocado bowl'],
        'spinach': ['spinach', 'sautéed spinach'],
        'broccoli': ['broccoli', 'roasted vegetables'],
        'quinoa': ['quinoa', 'quinoa bowl', 'quinoa salad'],
        'greek_yogurt': ['Greek yogurt', 'yogurt parfait'],
        'berries': ['berries', 'berry smoothie'],
        'nuts': ['nuts', 'mixed nuts', 'almonds']
    }
    
    for day in weekly_plan:
        for meal_type in weekly_plan[day]:
            if meal_type == 'snacks':
                for snack in weekly_plan[day][meal_type]:
                    for ingredient, keywords in ingredient_map.items():
                        if any(keyword.lower() in snack.lower() for keyword in keywords):
                            ingredients.add(ingredient.replace('_', ' ').title())
            else:
                meal = weekly_plan[day][meal_type]
                for ingredient, keywords in ingredient_map.items():
                    if any(keyword.lower() in meal.lower() for keyword in keywords):
                        ingredients.add(ingredient.replace('_', ' ').title())
    
    return sorted(list(ingredients))

def generate_fitness_plan(genetic_data, user):
    # Base fitness plan
    fitness_plan = {
        'name': 'Mixed Training',
        'exercises': ['HIIT', 'Circuit training', 'Yoga', 'Pilates'],
        'duration': '30-45 minutes',
        'frequency': '4-5 times per week',
        'weekly_schedule': {
            'Monday': 'Strength Training - Upper Body',
            'Tuesday': 'Cardio - 30 min run',
            'Wednesday': 'Strength Training - Lower Body',
            'Thursday': 'HIIT Workout',
            'Friday': 'Yoga/Flexibility',
            'Saturday': 'Active Recovery - Walk',
            'Sunday': 'Rest Day'
        }
    }
    
    # Adjust based on user's activity level and age
    if user.activity_level == 'sedentary':
        fitness_plan['frequency'] = '3-4 times per week'
        fitness_plan['duration'] = '20-30 minutes'
        fitness_plan['weekly_schedule']['Tuesday'] = 'Light walk - 20 min'
        fitness_plan['weekly_schedule']['Thursday'] = 'Beginner yoga'
    elif user.activity_level in ['very', 'extra']:
        fitness_plan['frequency'] = '6-7 times per week'
        fitness_plan['duration'] = '45-60 minutes'
    
    if user.age and user.age > 50:
        fitness_plan['exercises'] = ['Low-impact cardio', 'Strength training', 'Flexibility', 'Balance exercises']
        fitness_plan['weekly_schedule']['Thursday'] = 'Balance and flexibility'
    
    return fitness_plan

@app.route('/test-visibility')
def test_visibility():
    return render_template('test_visibility.html')

@app.route('/debug-form')
def debug_form():
    """Debug route to test form creation"""
    try:
        form = RegistrationForm()
        return f"Form created successfully: {form.__class__.__name__}"
    except Exception as e:
        return f"Form creation error: {str(e)}"

# Initialize database on startup
def create_tables():
    """Create database tables if they don't exist"""
    with app.app_context():
        try:
            db.create_all()
            print("✅ Database tables created successfully!")
            
            # Create demo user if it doesn't exist
            demo_user = User.query.filter_by(email='demo@genefit.com').first()
            if not demo_user:
                demo_user = User(
                    username='demo',
                    email='demo@genefit.com',
                    first_name='Demo',
                    last_name='User',
                    age=30,
                    gender='other',
                    height=175,
                    weight=70,
                    activity_level='moderate'
                )
                demo_user.set_password('demo123')
                db.session.add(demo_user)
                db.session.commit()
                print("✅ Demo user created successfully!")
            else:
                print("✅ Demo user already exists!")
                
        except Exception as e:
            print(f"❌ Error creating database tables: {e}")

# Create tables on import
create_tables()

if __name__ == '__main__':
    # Development server
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') != 'production'
    
    print(f"🚀 Starting GeneFit server on port {port}")
    print(f"🔧 Debug mode: {debug}")
    print(f"💾 Database: {app.config['SQLALCHEMY_DATABASE_URI']}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)