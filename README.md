# Weather# Weather Application

Lab Assignment 1 — Working with a Public REST API Using Python.

## Description
A Python program that connects to a public REST API (OpenWeatherMap),
parses the JSON response, stores the data in a custom class, and prints
a formatted weather summary.

## Features
- Object-Oriented design (WeatherClient and WeatherReport classes)
- JSON parsing of nested API responses
- API key stored securely in a .env file
- Error handling for timeouts, HTTP errors and invalid data
- Runs in DEMO mode with sample data when no API key is provided

## Requirements
- Python 3.10 or newer
- requests
- python-dotenv

## Setup
1. Create a virtual environment:
   python -m venv .venv
2. Activate it:
   .venv\Scripts\activate
3. Install dependencies:
   pip install -r requirements.txt
4. Create a .env file and add your key:
   WEATHER_API_KEY=your_api_key_here

## Run
python main.py

## Note
The .env file is excluded from this repository via .gitignore
to keep the API key private.
