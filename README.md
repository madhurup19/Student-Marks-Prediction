# Student Marks Prediction using Machine Learning

## Project Overview
Student Marks Prediction is a simple web-based application that uses Machine Learning to predict students' marks based on their study hours.

## Technologies Used
- Python
- Flask
- Machine Learning
- HTML and CSS
- Matplotlib
- Docker
- Git and GitHub
- GitHub Actions

## Features
- Enter student name and study hours.
- Predict estimated marks.
- Display student performance category.
- Provide study suggestions.
- View prediction history.
- Display performance chart.

## Machine Learning
The project uses a simple Linear Regression model trained on sample data to estimate marks based on study hours.

**Note:** This is an educational prototype. Predictions are based on sample data and are not validated for real-world academic assessment.

## DevOps Implementation
- Git and GitHub for version control.
- Docker for application containerization.
- GitHub Actions for Continuous Integration (CI).
- Automatic Python syntax checking on code push.

## How to Run the Project

```bash
pip install -r requirements.txt
python app.py
```

Open your browser and visit:

```text
http://localhost:5000
```

## Docker Commands

```bash
docker build -t student-marks-prediction .
docker run -p 5000:5000 student-marks-prediction
```

## Project Structure

```text
Student-Marks-Prediction/
├── app.py
├── model.py
├── Dockerfile
├── requirements.txt
├── static/
├── templates/
└── .github/
    └── workflows/
```

## Author
Madhur Gupta
