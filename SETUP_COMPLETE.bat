@echo off
REM Complete Setup Script for Journal Paper Classifier
echo ============================================================
echo Journal Paper Classifier - Complete Setup
echo ============================================================
echo.

REM Check Python
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo.

REM Check Java
echo [2/5] Checking Java installation (required for Spark)...
java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: Java is not installed or not in PATH
    echo Spark requires Java 8 or 11
    echo Download from: https://adoptium.net/
    echo.
) else (
    java -version
    echo.
)

REM Install Python dependencies
echo [3/5] Installing Python dependencies...
echo This may take a few minutes...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

REM Setup environment file
echo [4/5] Setting up environment file...
if not exist .env (
    copy .env.example .env
    echo Created .env file from template
    echo.
    echo IMPORTANT: You need to add your Groq API key to the .env file
    echo.
    echo Steps:
    echo 1. Get free API key from: https://console.groq.com
    echo 2. Open .env file in this directory
    echo 3. Replace 'your-groq-api-key-here' with your actual key
    echo 4. Save the file
    echo.
    echo See GROQ_SETUP.md for detailed instructions
    echo.
) else (
    echo .env file already exists
    echo.
)

REM Create output directories
echo [5/5] Creating output directories...
python -c "import config" 2>nul
if %errorlevel% equ 0 (
    echo Output directories created successfully!
) else (
    echo Note: Output directories will be created on first run
)
echo.

echo ============================================================
echo Setup Complete!
echo ============================================================
echo.
echo Next Steps:
echo.
echo 1. Get Groq API Key (FREE):
echo    - Visit: https://console.groq.com
echo    - Sign up and create an API key
echo    - See GROQ_SETUP.md for details
echo.
echo 2. Add API key to .env file:
echo    - Open .env in a text editor
echo    - Replace 'your-groq-api-key-here' with your key
echo.
echo 3. Install and Start Kafka:
echo    - Download from: https://kafka.apache.org/downloads
echo    - See QUICKSTART.md for setup instructions
echo.
echo 4. Test the classifier:
echo    python test_classifier.py
echo.
echo 5. Start the system:
echo    python spark_streaming_consumer.py
echo.
echo Documentation:
echo - README.md         : Complete guide
echo - QUICKSTART.md     : Quick start guide
echo - GROQ_SETUP.md     : Groq API setup
echo - ARCHITECTURE.md   : System architecture
echo.
echo ============================================================
pause
