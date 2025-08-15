@echo off
echo Installing GeneFit - Personalized Fitness & Diet Planner
echo =====================================================

echo.
echo Step 1: Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Step 2: Setting up environment...
if not exist .env (
    copy .env.example .env
    echo Created .env file from template
)

echo.
echo Step 3: Starting the application...
echo.
echo GeneFit will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py

pause