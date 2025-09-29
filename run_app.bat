@echo off
REM ============================================
REM Batch file to run the Streamlit insurance app
REM ============================================

REM Go to the project directory
cd /d "C:\Users\ADMIN\OneDrive\Desktop\Project"

REM Activate the virtual environment
call venv\Scripts\activate

REM Run the Streamlit app
streamlit run frontend.py

REM Keep the terminal open after execution
pause
