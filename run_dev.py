#!/usr/bin/env python3
"""
Script to run FastAPI development server using the virtual environment
"""
import subprocess
import sys
import os

def main():
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the virtual environment Python executable
    venv_python = os.path.join(script_dir, "venv", "Scripts", "python.exe")
    
    # Check if virtual environment exists
    if not os.path.exists(venv_python):
        print("Virtual environment not found. Creating one...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], cwd=script_dir)
        
        # Install requirements
        print("Installing requirements...")
        subprocess.run([venv_python, "-m", "pip", "install", "-r", "requirements.txt"], cwd=script_dir)
    
    # Run FastAPI development server
    print("Starting FastAPI development server...")
    subprocess.run([venv_python, "-m", "uvicorn", "main:app", "--reload"], cwd=script_dir)

if __name__ == "__main__":
    main()
