# 🧭 AI Personal Learning Path Generator

An AI-powered web app that creates a personalised study plan for any goal. You enter what you want to learn, your current level and your daily study time. The app gives you a step-by-step path with topics, days, mini projects and a finish date.

## Features

- Works for any goal: programming, exams, music, careers and more
- Path is personalised using your goal, level and hours per day
- Step cards with topics and number of days
- Tick boxes with a progress bar to track your learning
- Finish date calculated from the total days
- Mini project idea for every step
- Download your path as a text file

## Tech Stack

- Python
- Streamlit
- Google Gemini API

## Installation Steps

1. Clone the repository

```
git clone https://github.com/abinayaem2804/ai-personal-learning-path-generator.git
cd ai-personal-learning-path-generator
```

2. Install the libraries

```
python -m pip install -r requirements.txt
```

3. Create a file named `.env` and add your Gemini API key

```
GEMINI_API_KEY=your_key_here
```

4. Run the app

```
python -m streamlit run app.py
```

## How It Works

1. Enter your goal, level and study hours per day.
2. The app sends these details to Gemini as a prompt.
3. Gemini returns the learning path as JSON.
4. The app shows it as cards, with progress tracking and a download option.

## Future Enhancements

- Save progress so it stays after closing the browser
- Add free learning resource links for each step
- Support Tamil and other languages

## Author

Abinaya E.M