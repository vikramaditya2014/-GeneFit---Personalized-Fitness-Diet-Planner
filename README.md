# GeneFit - Personalized Fitness & Diet Planner

A web application that provides personalized fitness and nutrition recommendations based on genetic traits analysis.

## Features

- **Genetic Analysis**: Analyze key genetic variants affecting metabolism and fitness
- **Personalized Nutrition**: Custom meal plans based on genetic predispositions
- **Fitness Planning**: Tailored workout routines optimized for your genetic profile
- **Progress Tracking**: Monitor your fitness journey and achievements
- **Interactive Dashboard**: Comprehensive overview of your health profile

## Genetic Traits Analyzed

- Lactose Intolerance
- Caffeine Sensitivity
- Vitamin D Deficiency Risk
- Alcohol Metabolism
- Carbohydrate Sensitivity

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Deployment**: Heroku-ready with Gunicorn
- **Storage**: Session-based (no database required for demo)

## Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd geneFit
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

### Deploy to Heroku

1. **Install Heroku CLI**
   Download from [heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create a new Heroku app**
   ```bash
   heroku create your-app-name
   ```

4. **Deploy**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

5. **Open your app**
   ```bash
   heroku open
   ```

### Deploy to Vercel

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Deploy**
   ```bash
   vercel
   ```

## Project Structure

```
geneFit/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku deployment config
├── runtime.txt           # Python version specification
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── genetic_test.html
│   ├── dashboard.html
│   ├── meal_plan.html
│   └── fitness_plan.html
├── static/               # Static assets
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── README.md
```

## Usage Guide

### 1. Genetic Analysis
- Visit the "Genetic Test" page
- Select your genetic variants for each trait
- Use "Simulate Genetic Test" for demo purposes
- Submit to generate your personalized plan

### 2. View Dashboard
- See your genetic profile summary
- Review personalized recommendations
- Access meal and fitness plans

### 3. Meal Planning
- Browse personalized meal options
- View nutritional guidelines
- Plan your weekly meals

### 4. Fitness Planning
- Follow your customized workout routine
- Track progress and log workouts
- View detailed exercise instructions

## Customization

### Adding New Genetic Traits

1. **Update the GENETIC_TRAITS dictionary in app.py**
   ```python
   'new_trait': {
       'name': 'New Trait Name',
       'description': 'Description of the trait',
       'variants': {
           'AA': {'risk': 'Low', 'recommendation': 'Your recommendation'},
           # Add more variants
       }
   }
   ```

2. **Update the recommendation logic**
   Modify the `generate_recommendations()` function to handle the new trait.

### Styling Customization

- Edit `static/css/style.css` to customize the appearance
- Modify Bootstrap classes in templates for layout changes
- Update color scheme in CSS variables

### Adding New Features

- Create new routes in `app.py`
- Add corresponding HTML templates
- Update navigation in `base.html`

## Security Considerations

⚠️ **Important**: This is a demonstration application. For production use:

- Change the secret key in `app.py`
- Implement proper user authentication
- Use a secure database for data storage
- Add input validation and sanitization
- Implement HTTPS
- Add rate limiting

## Disclaimer

This application is for educational and demonstration purposes only. The genetic analysis is simplified and should not be used for actual medical decisions. Always consult with healthcare professionals for personalized medical advice.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For questions or issues:
- Create an issue on GitHub
- Check the documentation
- Review the code comments

## Future Enhancements

- Integration with real genetic testing APIs
- User authentication and profiles
- Database storage for user data
- Mobile app development
- Advanced analytics and reporting
- Integration with fitness trackers
- Nutritionist consultation features

---

**Built with ❤️ for personalized health and fitness**